"""
Agent Base Classes — Core interfaces and base implementations for all agents.

This module defines:
- IAgent: Interface that all agents must implement
- BaseAgent: Abstract base class with common functionality
- AgentState: Agent lifecycle states
- AgentMessage: Message data model
- AgentResponse: Response data model
"""

from __future__ import annotations

import asyncio
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, Dict, List, Any
import uuid


class AgentState(Enum):
    """Agent lifecycle states"""
    IDLE = "idle"
    PROCESSING = "processing"
    ERROR = "error"
    DISABLED = "disabled"


@dataclass
class AgentMessage:
    """Message data model for agent communication"""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    content: str = ""
    sender: str = ""
    recipient: str = ""
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary"""
        return {
            "id": self.id,
            "content": self.content,
            "sender": self.sender,
            "recipient": self.recipient,
            "timestamp": self.timestamp.isoformat(),
            "metadata": self.metadata,
        }


@dataclass
class AgentResponse:
    """Response data model from agent processing"""
    agent_id: str
    content: Optional[str]
    success: bool
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> Dict[str, Any]:
        """Convert response to dictionary"""
        return {
            "agent_id": self.agent_id,
            "content": self.content,
            "success": self.success,
            "error": self.error,
            "timestamp": self.timestamp.isoformat(),
            "metadata": self.metadata,
        }


class IAgent(ABC):
    """
    Interface that all agents must implement.

    Every agent in Agora must:
    - Have a unique ID, name, and type
    - Declare its capabilities
    - Implement the process method
    - Track its state
    """

    def __init__(self, id: str, name: str, type: str, capabilities: List[str]):
        """
        Initialize the agent.

        Args:
            id: Unique identifier for this agent
            name: Human-readable name
            type: Agent type (e.g., "claude", "codex", "openclaw")
            capabilities: List of capabilities this agent provides
        """
        raise NotImplementedError

    @abstractmethod
    async def process(self, message: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Process a message and return a response.

        Args:
            message: The message content to process
            context: Optional context information

        Returns:
            The agent's response as a string

        Raises:
            Exception: If processing fails
        """
        pass

    @abstractmethod
    def get_status(self) -> Dict[str, Any]:
        """
        Get the current status of the agent.

        Returns:
            Dictionary containing agent status information
        """
        pass

    @abstractmethod
    def has_capability(self, capability: str) -> bool:
        """
        Check if agent has a specific capability.

        Args:
            capability: Capability to check

        Returns:
            True if agent has the capability
        """
        pass


class BaseAgent(IAgent):
    """
    Abstract base class for all agents with common functionality.

    Provides:
    - State management
    - Capability tracking
    - Status reporting
    - Error handling
    """

    def __init__(
        self,
        id: str,
        name: str,
        type: str,
        capabilities: List[str],
        model: Optional[str] = None,
        max_tokens: int = 4096,
        temperature: float = 0.7,
    ):
        """
        Initialize the base agent.

        Args:
            id: Unique identifier
            name: Human-readable name
            type: Agent type
            capabilities: List of capabilities
            model: Model name (if applicable)
            max_tokens: Maximum tokens for responses
            temperature: Sampling temperature
        """
        self.id = id
        self.name = name
        self.type = type
        self.capabilities = list(capabilities)  # Make mutable copy
        self.model = model
        self.max_tokens = max_tokens
        self.temperature = temperature
        self._state = AgentState.IDLE
        self._error: Optional[str] = None
        self._created_at = datetime.now()

    @abstractmethod
    async def process(self, message: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Process a message. Must be implemented by concrete agents.

        Args:
            message: Message to process
            context: Optional context

        Returns:
            Agent response
        """
        pass

    def get_status(self) -> Dict[str, Any]:
        """Get current agent status"""
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "state": self._state.value,
            "capabilities": self.capabilities.copy(),
            "model": self.model,
            "created_at": self._created_at.isoformat(),
            "error": self._error,
        }

    def to_dict(self) -> Dict[str, Any]:
        """Convert agent to dictionary representation"""
        return self.get_status()

    def has_capability(self, capability: str) -> bool:
        """Check if agent has a specific capability"""
        return capability in self.capabilities

    def add_capability(self, capability: str) -> None:
        """Add a new capability to the agent"""
        if capability not in self.capabilities:
            self.capabilities.append(capability)

    def remove_capability(self, capability: str) -> None:
        """Remove a capability from the agent"""
        if capability in self.capabilities:
            self.capabilities.remove(capability)

    def set_state(self, state: AgentState) -> None:
        """Set the agent state"""
        self._state = state
        if state == AgentState.IDLE:
            self._error = None

    def get_state(self) -> AgentState:
        """Get the current agent state"""
        return self._state

    def set_error(self, error: str) -> None:
        """Set an error and transition to ERROR state"""
        self._error = error
        self._state = AgentState.ERROR

    @property
    def state(self) -> AgentState:
        """Property accessor for state"""
        return self._state

    @state.setter
    def state(self, value: AgentState):
        """Property setter for state"""
        self._state = value
