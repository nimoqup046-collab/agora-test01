"""
Unit tests for Task Scheduler (TDD - Write tests first!)

Tests the task scheduling and execution functionality:
1. Task submission and queueing
2. Priority-based scheduling
3. Parallel execution
4. Task status tracking
5. Worker pool management
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock
from typing import Dict
from datetime import datetime

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from orchestration.task_scheduler import TaskScheduler, Task, TaskStatus


class TestTaskScheduler:
    """Test suite for TaskScheduler"""

    @pytest.fixture
    def scheduler(self) -> TaskScheduler:
        """Create a TaskScheduler instance"""
        return TaskScheduler(max_workers=2)

    @pytest.fixture
    def sample_task(self) -> Task:
        """Create a sample task"""
        return Task(
            id="task-1",
            type="code_review",
            payload={"code": "def foo(): pass"},
            priority=5,
            agent_id="claude",
        )

    def test_scheduler_initialization(self, scheduler: TaskScheduler):
        """Test that scheduler initializes correctly"""
        assert scheduler is not None
        assert scheduler.max_workers == 2
        assert len(scheduler.pending_tasks) == 0
        assert len(scheduler.active_tasks) == 0

    def test_submit_task(self, scheduler: TaskScheduler, sample_task: Task):
        """Test submitting a task to the scheduler"""
        task_id = scheduler.submit(sample_task)

        assert task_id == sample_task.id
        # Check task is in pending queue (list doesn't support 'in' for objects)
        in_pending = any(t.id == sample_task.id for t in scheduler.pending_tasks)
        assert in_pending

    def test_task_status_tracking(self, scheduler: TaskScheduler, sample_task: Task):
        """Test tracking task status through lifecycle"""
        scheduler.submit(sample_task)

        # Initial status
        status = scheduler.get_status(sample_task.id)
        assert status == TaskStatus.PENDING

        # Simulate task becoming active
        scheduler.active_tasks[sample_task.id] = sample_task
        status = scheduler.get_status(sample_task.id)
        assert status == TaskStatus.ACTIVE

    def test_priority_ordering(self, scheduler: TaskScheduler):
        """Test that higher priority tasks are executed first"""
        low_priority = Task(id="low", type="test", payload={}, priority=1, agent_id="agent1")
        high_priority = Task(id="high", type="test", payload={}, priority=10, agent_id="agent1")
        medium_priority = Task(id="medium", type="test", payload={}, priority=5, agent_id="agent1")

        scheduler.submit(low_priority)
        scheduler.submit(high_priority)
        scheduler.submit(medium_priority)

        # Should get high priority task first
        next_task = scheduler.get_next_task()
        assert next_task.id == "high"

    def test_cancel_task(self, scheduler: TaskScheduler, sample_task: Task):
        """Test canceling a pending task"""
        scheduler.submit(sample_task)

        result = scheduler.cancel(sample_task.id)

        assert result is True
        # Check it's no longer in pending queue
        in_pending = any(t.id == sample_task.id for t in scheduler.pending_tasks)
        assert not in_pending

    def test_worker_count_limit(self, scheduler: TaskScheduler):
        """Test that worker count is respected"""
        # Submit more tasks than workers
        for i in range(5):
            task = Task(id=f"task-{i}", type="test", payload={}, priority=5, agent_id="agent1")
            scheduler.submit(task)

        # Can only run max_workers tasks at once
        available = scheduler.get_available_worker_count()
        assert available == 2

    def test_task_completion(self, scheduler: TaskScheduler, sample_task: Task):
        """Test marking a task as completed"""
        scheduler.submit(sample_task)
        # Simulate task becoming active
        scheduler.active_tasks[sample_task.id] = sample_task

        scheduler.mark_completed(sample_task.id, result="Success")

        assert sample_task.id not in scheduler.active_tasks
        assert sample_task.id in scheduler.completed_tasks
        assert scheduler.completed_tasks[sample_task.id].result == "Success"

    def test_task_failure(self, scheduler: TaskScheduler, sample_task: Task):
        """Test marking a task as failed"""
        scheduler.submit(sample_task)
        # Simulate task becoming active
        scheduler.active_tasks[sample_task.id] = sample_task

        scheduler.mark_failed(sample_task.id, error="Something went wrong")

        assert sample_task.id not in scheduler.active_tasks
        assert sample_task.id in scheduler.failed_tasks
        assert scheduler.failed_tasks[sample_task.id].error == "Something went wrong"

    @pytest.mark.asyncio
    async def test_parallel_task_execution(self, scheduler: TaskScheduler):
        """Test that tasks can be executed in parallel"""
        executed = []

        async def mock_executor(task: Task):
            await asyncio.sleep(0.1)
            executed.append(task.id)
            return f"Result for {task.id}"

        # Submit multiple tasks
        for i in range(3):
            task = Task(id=f"task-{i}", type="test", payload={}, priority=5, agent_id="agent1")
            scheduler.submit(task)

        # Execute all tasks
        results = await scheduler.execute_all(mock_executor)

        assert len(results) == 3
        assert len(executed) == 3

    def test_task_statistics(self, scheduler: TaskScheduler):
        """Test getting scheduler statistics"""
        # Submit some tasks
        for i in range(3):
            task = Task(id=f"task-{i}", type="test", payload={}, priority=5, agent_id="agent1")
            scheduler.submit(task)

        stats = scheduler.get_statistics()

        assert stats["pending"] == 3
        assert stats["active"] == 0
        assert stats["completed"] == 0
        assert stats["failed"] == 0
