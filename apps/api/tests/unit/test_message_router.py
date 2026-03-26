"""
Unit tests for Message Router (TDD - Write tests first!)

This module tests the message routing functionality that:
1. Routes messages to appropriate agents based on capability
2. Handles broadcast messages
3. Manages message priorities
4. Implements routing strategies (round-robin, load-balanced, capability-based)
"""

import pytest
import sys
import os
from unittest.mock import AsyncMock, MagicMock
from typing import Dict, List

# Add parent directories to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from orchestration.message_router import MessageRouter, Message, RoutingStrategy


class TestMessageRouter:
    """Test suite for MessageRouter"""

    @pytest.fixture
    def router(self) -> MessageRouter:
        """Create a MessageRouter instance for testing"""
        return MessageRouter()

    @pytest.fixture
    def sample_agents(self) -> Dict[str, MagicMock]:
        """Create sample agents for routing"""
        agents = {
            "claude": MagicMock(capabilities=["code_review", "analysis", "debugging"]),
            "codex": MagicMock(capabilities=["code_generation", "refactoring"]),
            "openclaw": MagicMock(capabilities=["web_scraping", "data_extraction"]),
        }
        # Mock process method
        for agent in agents.values():
            agent.process = AsyncMock(return_value="Response")
        return agents

    @pytest.fixture
    def sample_message(self) -> Message:
        """Create a sample message for testing"""
        return Message(
            id="test-msg-1",
            content="Review this Python code",
            sender="user",
            required_capability="code_review",
            priority=5,
        )

    def test_router_initialization(self, router: MessageRouter):
        """Test that router initializes correctly"""
        assert router is not None
        assert len(router.agents) == 0
        assert router.strategy == RoutingStrategy.CAPABILITY_BASED

    def test_register_agent(self, router: MessageRouter, sample_agents: Dict[str, MagicMock]):
        """Test registering agents to the router"""
        router.register_agent("claude", sample_agents["claude"])
        assert "claude" in router.agents
        assert router.agents["claude"].capabilities == ["code_review", "analysis", "debugging"]

    def test_route_by_capability(self, router: MessageRouter, sample_agents: Dict[str, MagicMock], sample_message: Message):
        """Test routing messages based on agent capabilities"""
        # Register agents
        for name, agent in sample_agents.items():
            router.register_agent(name, agent)

        # Route message
        target_agent = router.route(sample_message)

        # Should route to claude (has code_review capability)
        assert target_agent == "claude"

    def test_route_broadcast(self, router: MessageRouter, sample_agents: Dict[str, MagicMock]):
        """Test broadcasting messages to all agents"""
        for name, agent in sample_agents.items():
            router.register_agent(name, agent)

        broadcast_msg = Message(
            id="broadcast-1",
            content="Emergency announcement",
            sender="system",
            broadcast=True,
        )

        targets = router.route(broadcast_msg)

        assert len(targets) == 3
        assert set(targets) == {"claude", "codex", "openclaw"}

    def test_load_balancing(self, router: MessageRouter, sample_agents: Dict[str, MagicMock]):
        """Test load balancing across multiple agents with same capability"""
        # Add two agents with same capability
        agent1 = MagicMock(capabilities=["code_generation"])
        agent2 = MagicMock(capabilities=["code_generation"])
        agent1.process = AsyncMock(return_value="Response from agent1")
        agent2.process = AsyncMock(return_value="Response from agent2")

        router.register_agent("codex1", agent1)
        router.register_agent("codex2", agent2)
        router.set_strategy(RoutingStrategy.ROUND_ROBIN)

        msg = Message(
            id="test-1",
            content="Generate code",
            sender="user",
            required_capability="code_generation",
        )

        # Should alternate between agents
        target1 = router.route(msg)
        target2 = router.route(msg)
        target3 = router.route(msg)

        assert target1 != target2 or target1 != target3  # Should distribute

    def test_message_priority_queue(self, router: MessageRouter):
        """Test that messages are processed by priority"""
        msg_low = Message(id="low", content="Low priority", sender="user", priority=1)
        msg_high = Message(id="high", content="High priority", sender="user", priority=10)

        router.enqueue(msg_low)
        router.enqueue(msg_high)

        # High priority should be dequeued first
        next_msg = router.dequeue()
        assert next_msg.id == "high"

    def test_no_capable_agent_error(self, router: MessageRouter, sample_agents: Dict[str, MagicMock], sample_message: Message):
        """Test error handling when no agent has required capability"""
        for name, agent in sample_agents.items():
            router.register_agent(name, agent)

        # Request capability nobody has
        sample_message.required_capability = "telepathy"

        with pytest.raises(ValueError, match="No agent capable of"):
            router.route(sample_message)

    @pytest.mark.asyncio
    async def test_async_message_processing(self, router: MessageRouter, sample_agents: Dict[str, MagicMock], sample_message: Message):
        """Test async message processing through router"""
        router.register_agent("claude", sample_agents["claude"])

        response = await router.process_message(sample_message)

        assert response == "Response"
        sample_agents["claude"].process.assert_called_once()
