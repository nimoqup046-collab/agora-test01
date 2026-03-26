"""
Task Scheduler — Manages task queuing, scheduling, and execution.

Features:
- Priority-based task queue
- Worker pool management
- Parallel task execution
- Task status tracking
- Statistics and monitoring
"""

from __future__ import annotations

import asyncio
import heapq
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, Dict, List, Callable, Awaitable
import uuid


class TaskStatus(Enum):
    """Task lifecycle status"""
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """Task data model"""
    id: str
    type: str
    payload: dict
    priority: int = 5
    agent_id: str = None
    created_at: datetime = field(default_factory=datetime.now)
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[any] = None
    error: Optional[str] = None

    def __lt__(self, other):
        """For priority queue comparison"""
        return self.priority > other.priority


@dataclass
class TaskStatistics:
    """Scheduler statistics"""
    pending: int = 0
    active: int = 0
    completed: int = 0
    failed: int = 0
    cancelled: int = 0
    total_processed: int = 0


class TaskScheduler:
    """
    Manages task scheduling and execution with worker pools.

    Features:
    - Priority queue
    - Worker pool limits
    - Status tracking
    - Statistics
    """

    def __init__(self, max_workers: int = 3):
        self.max_workers = max_workers
        self.pending_tasks: List[Task] = []
        self.active_tasks: Dict[str, Task] = {}
        self.completed_tasks: Dict[str, Task] = {}
        self.failed_tasks: Dict[str, Task] = {}
        self._task_semaphore = asyncio.Semaphore(max_workers)

    def submit(self, task: Task) -> str:
        """
        Submit a task to the scheduler.

        Args:
            task: Task to submit

        Returns:
            Task ID
        """
        heapq.heappush(self.pending_tasks, task)
        return task.id

    def get_next_task(self) -> Optional[Task]:
        """
        Get the next highest priority task.

        Returns:
            Task or None if no tasks pending
        """
        if self.pending_tasks:
            return heapq.heappop(self.pending_tasks)
        return None

    def get_status(self, task_id: str) -> Optional[TaskStatus]:
        """
        Get the status of a task.

        Args:
            task_id: Task ID to check

        Returns:
            Task status or None if task not found
        """
        # Check in all task stores
        if task_id in self.active_tasks:
            return TaskStatus.ACTIVE
        elif task_id in self.completed_tasks:
            return TaskStatus.COMPLETED
        elif task_id in self.failed_tasks:
            return TaskStatus.FAILED

        # Check in pending queue
        for task in self.pending_tasks:
            if task.id == task_id:
                return task.status

        return None

    def cancel(self, task_id: str) -> bool:
        """
        Cancel a pending task.

        Args:
            task_id: Task ID to cancel

        Returns:
            True if cancelled, False if not found
        """
        # Remove from pending queue
        for i, task in enumerate(self.pending_tasks):
            if task.id == task_id:
                task.status = TaskStatus.CANCELLED
                self.pending_tasks.pop(i)
                heapq.heapify(self.pending_tasks)
                return True

        # Cannot cancel active tasks
        if task_id in self.active_tasks:
            return False

        return False

    def mark_completed(self, task_id: str, result: any = None) -> None:
        """
        Mark a task as completed.

        Args:
            task_id: Task ID
            result: Task result
        """
        if task_id in self.active_tasks:
            task = self.active_tasks.pop(task_id)
            task.status = TaskStatus.COMPLETED
            task.result = result
            self.completed_tasks[task_id] = task

    def mark_failed(self, task_id: str, error: str) -> None:
        """
        Mark a task as failed.

        Args:
            task_id: Task ID
            error: Error message
        """
        if task_id in self.active_tasks:
            task = self.active_tasks.pop(task_id)
            task.status = TaskStatus.FAILED
            task.error = error
            self.failed_tasks[task_id] = task

    def get_available_worker_count(self) -> int:
        """Get number of available workers"""
        return self.max_workers - len(self.active_tasks)

    async def execute_all(
        self,
        executor: Callable[[Task], Awaitable[any]]
    ) -> List[any]:
        """
        Execute all pending tasks with the given executor function.

        Args:
            executor: Async function to execute each task

        Returns:
            List of results
        """
        results = []

        while self.pending_tasks or self.active_tasks:
            # Get next task if workers available
            if self.pending_tasks and self.get_available_worker_count() > 0:
                task = self.get_next_task()
                self.active_tasks[task.id] = task
                task.status = TaskStatus.ACTIVE

                # Execute task in background
                asyncio.create_task(self._execute_task(task, executor))

            # Wait a bit for tasks to complete
            await asyncio.sleep(0.01)

        # Collect results
        for task in self.completed_tasks.values():
            results.append(task.result)

        return results

    async def _execute_task(
        self,
        task: Task,
        executor: Callable[[Task], Awaitable[any]]
    ) -> None:
        """
        Execute a single task.

        Args:
            task: Task to execute
            executor: Executor function
        """
        try:
            result = await executor(task)
            self.mark_completed(task.id, result)
        except Exception as e:
            self.mark_failed(task.id, str(e))

    def get_statistics(self) -> Dict[str, int]:
        """
        Get scheduler statistics.

        Returns:
            Dictionary with statistics
        """
        return {
            "pending": len(self.pending_tasks),
            "active": len(self.active_tasks),
            "completed": len(self.completed_tasks),
            "failed": len(self.failed_tasks),
            "cancelled": sum(1 for t in self.pending_tasks if t.status == TaskStatus.CANCELLED),
            "total_processed": len(self.completed_tasks) + len(self.failed_tasks),
        }

    def clear_completed(self) -> None:
        """Clear all completed tasks from memory"""
        self.completed_tasks.clear()

    def clear_failed(self) -> None:
        """Clear all failed tasks from memory"""
        self.failed_tasks.clear()
