"""
Unit tests for Agent Base Classes and Interfaces (TDD - Write tests first!)

Tests the core agent functionality:
1. Agent initialization and configuration
2. Message processing (sync and async)
3. Capability management
4. State tracking
5. Error handling
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
from typing import Dict, List
from abc import ABC, abstractmethod

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from orchestration.agent_base import IAgent, BaseAgent, AgentState, AgentMessage, AgentResponse


class TestIAgent:
    """Test suite for IAgent interface"""

    def test_iaction_is_abstract(self):
        """Test that IAgent cannot be instantiated directly"""
        with pytest.raises(TypeError):
            IAgent()

    def test_iaction_requires_process_method(self):
        """Test that IAgent requires process method implementation"""
        # This should raise TypeError if process is not implemented
        class IncompleteAgent(IAgent):
            def __init__(self):
                self.id = "incomplete"
                self.name = "Incomplete"
                self.type = "incomplete"
                self.capabilities = []

        with pytest.raises(TypeError):
            IncompleteAgent()


class TestBaseAgent:
    """Test suite for BaseAgent implementation"""

    @pytest.fixture
    def sample_config(self) -> dict:
        """Sample agent configuration"""
        return {
            "id": "test-agent-1",
            "name": "Test Agent",
            "type": "claude",
            "model": "claude-opus-4-6",
            "capabilities": ["code_review", "analysis"],
            "max_tokens": 4096,
            "temperature": 0.7,
        }

    @pytest.fixture
    def agent(self, sample_config: dict) -> BaseAgent:
        """Create a concrete agent for testing"""
        class ConcreteAgent(BaseAgent):
            async def process(self, message: str, context: dict = None) -> str:
                return f"Processed: {message}"

        return ConcreteAgent(**sample_config)

    def test_agent_initialization(self, agent: BaseAgent, sample_config: dict):
        """Test agent initializes with correct properties"""
        assert agent.id == sample_config["id"]
        assert agent.name == sample_config["name"]
        assert agent.type == sample_config["type"]
        assert agent.capabilities == sample_config["capabilities"]
        assert agent.state == AgentState.IDLE

    def test_agent_state_transitions(self, agent: BaseAgent):
        """Test agent state transitions"""
        # Initial state
        assert agent.state == AgentState.IDLE

        # Transition to PROCESSING
        agent.set_state(AgentState.PROCESSING)
        assert agent.state == AgentState.PROCESSING

        # Transition to IDLE
        agent.set_state(AgentState.IDLE)
        assert agent.state == AgentState.IDLE

        # Transition to ERROR
        agent.set_state(AgentState.ERROR)
        assert agent.state == AgentState.ERROR

    def test_capability_check(self, agent: BaseAgent):
        """Test checking if agent has specific capability"""
        assert agent.has_capability("code_review")
        assert agent.has_capability("analysis")
        assert not agent.has_capability("web_scraping")

    def test_add_capability(self, agent: BaseAgent):
        """Test adding new capability to agent"""
        assert not agent.has_capability("debugging")
        agent.add_capability("debugging")
        assert agent.has_capability("debugging")

    def test_remove_capability(self, agent: BaseAgent):
        """Test removing capability from agent"""
        assert agent.has_capability("code_review")
        agent.remove_capability("code_review")
        assert not agent.has_capability("code_review")

    @pytest.mark.asyncio
    async def test_process_message(self, agent: BaseAgent):
        """Test processing a message"""
        response = await agent.process("Hello, agent!")

        assert response == "Processed: Hello, agent!"
        assert agent.state == AgentState.IDLE  # Should return to IDLE

    @pytest.mark.asyncio
    async def test_process_with_context(self, agent: BaseAgent):
        """Test processing with additional context"""
        context = {"user_id": "user123", "session_id": "sess456"}
        response = await agent.process("Test message", context)

        assert response is not None

    @pytest.mark.asyncio
    async def test_error_handling(self, agent: BaseAgent):
        """Test error handling in process method"""
        class FailingAgent(BaseAgent):
            async def process(self, message: str, context: dict = None) -> str:
                raise ValueError("Intentional error")

        failing_agent = FailingAgent(
            id="failing",
            name="Failing Agent",
            type="test",
            capabilities=[]
        )

        with pytest.raises(ValueError):
            await failing_agent.process("Test")

    def test_get_status(self, agent: BaseAgent):
        """Test getting agent status"""
        status = agent.get_status()

        assert status["id"] == agent.id
        assert status["name"] == agent.name
        assert status["type"] == agent.type
        assert status["state"] == AgentState.IDLE.value  # .value for string comparison
        assert "capabilities" in status

    def test_to_dict(self, agent: BaseAgent):
        """Test converting agent to dictionary"""
        agent_dict = agent.to_dict()

        assert agent_dict["id"] == agent.id
        assert agent_dict["name"] == agent.name
        assert agent_dict["type"] == agent.type
        assert agent_dict["capabilities"] == agent.capabilities


class TestAgentMessage:
    """Test suite for AgentMessage data class"""

    def test_message_creation(self):
        """Test creating a message"""
        message = AgentMessage(
            id="msg-1",
            content="Test message",
            sender="user",
            recipient="agent",
        )

        assert message.id == "msg-1"
        assert message.content == "Test message"
        assert message.sender == "user"
        assert message.recipient == "agent"


class TestAgentResponse:
    """Test suite for AgentResponse data class"""

    def test_response_creation(self):
        """Test creating a response"""
        response = AgentResponse(
            agent_id="agent-1",
            content="Response content",
            success=True,
        )

        assert response.agent_id == "agent-1"
        assert response.content == "Response content"
        assert response.success is True

    def test_response_with_error(self):
        """Test creating a failed response"""
        response = AgentResponse(
            agent_id="agent-1",
            content=None,
            success=False,
            error="Something went wrong",
        )

        assert response.success is False
        assert response.error == "Something went wrong"
