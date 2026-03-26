"""
Message Router — Routes messages to appropriate agents based on capabilities and strategies.

Implements multiple routing strategies:
- CAPABILITY_BASED: Routes to agents with required capability (load-balanced)
- ROUND_ROBIN: Distributes evenly across agents
- BROADCAST: Sends to all agents
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Dict, List, Callable
from collections import deque
import heapq


class RoutingStrategy(Enum):
    """Routing strategy options"""
    CAPABILITY_BASED = "capability_based"
    ROUND_ROBIN = "round_robin"
    LEAST_LOADED = "least_loaded"


@dataclass
class Message:
    """Message data model"""
    id: str
    content: str
    sender: str
    required_capability: Optional[str] = None
    broadcast: bool = False
    priority: int = 5
    metadata: dict = field(default_factory=dict)

    def __lt__(self, other):
        """For priority queue comparison"""
        return self.priority > other.priority


class MessageRouter:
    """
    Routes messages to appropriate agents based on capabilities and strategies.

    Features:
    - Capability-based routing
    - Load balancing
    - Priority queue
    - Broadcast support
    - Async message processing
    """

    def __init__(self, strategy: RoutingStrategy = RoutingStrategy.CAPABILITY_BASED):
        self.agents: Dict[str, "Agent"] = {}
        self.strategy = strategy
        self._round_robin_index = 0
        self._priority_queue: List[Message] = []
        self._message_queue = asyncio.Queue()

    def register_agent(self, name: str, agent: "Agent") -> None:
        """Register an agent with the router"""
        self.agents[name] = agent

    def set_strategy(self, strategy: RoutingStrategy) -> None:
        """Change the routing strategy"""
        self.strategy = strategy

    def route(self, message: Message) -> str | List[str]:
        """
        Route a message to appropriate agent(s).

        Returns:
            Agent name(s) that should receive the message

        Raises:
            ValueError: If no agent has the required capability
        """
        # Broadcast to all agents
        if message.broadcast:
            return list(self.agents.keys())

        # Route based on capability
        if message.required_capability:
            capable_agents = [
                name for name, agent in self.agents.items()
                if message.required_capability in getattr(agent, 'capabilities', [])
            ]

            if not capable_agents:
                raise ValueError(f"No agent capable of: {message.required_capability}")

            # Apply routing strategy
            if self.strategy == RoutingStrategy.ROUND_ROBIN:
                # Increment index after each route
                agent = capable_agents[self._round_robin_index % len(capable_agents)]
                self._round_robin_index += 1
                return agent
            elif self.strategy == RoutingStrategy.LEAST_LOADED:
                # Choose agent with least load
                return min(capable_agents, key=lambda n: getattr(self.agents[n], 'load', 0))
            else:  # CAPABILITY_BASED
                # Load balance across capable agents
                return capable_agents[0]  # Simple version, could be more sophisticated

        # No specific capability - route to first available
        return next(iter(self.agents.keys()))

    def enqueue(self, message: Message) -> None:
        """Add message to priority queue"""
        heapq.heappush(self._priority_queue, message)

    def dequeue(self) -> Optional[Message]:
        """Get highest priority message"""
        if self._priority_queue:
            return heapq.heappop(self._priority_queue)
        return None

    async def process_message(self, message: Message) -> str:
        """
        Process a message through the appropriate agent.

        Args:
            message: The message to process

        Returns:
            The agent's response
        """
        target = self.route(message)

        # Handle broadcast
        if isinstance(target, list):
            responses = []
            for agent_name in target:
                agent = self.agents[agent_name]
                if hasattr(agent, 'process'):
                    response = await agent.process(message.content, message.metadata)
                    responses.append(response)
            return "\n\n".join(responses)

        # Single target
        agent = self.agents[target]
        if hasattr(agent, 'process'):
            return await agent.process(message.content, message.metadata)

        raise AttributeError(f"Agent {target} has no process method")

    def list_agents(self) -> List[str]:
        """List all registered agent names"""
        return list(self.agents.keys())

    def get_agent_capabilities(self, agent_name: str) -> List[str]:
        """Get capabilities of a specific agent"""
        if agent_name in self.agents:
            return getattr(self.agents[agent_name], 'capabilities', [])
        return []

    def clear_queue(self) -> None:
        """Clear all pending messages"""
        self._priority_queue.clear()
