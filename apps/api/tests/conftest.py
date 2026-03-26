"""
Test configuration and fixtures for Agora API
"""

import pytest
import asyncio
import sys
import os
from typing import AsyncGenerator, Generator
from unittest.mock import AsyncMock, MagicMock

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient

try:
    from main import app
    from core.council import council
    from core.config import settings
except ImportError:
    # If running from outside the module
    pass


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
async def test_client() -> AsyncGenerator[TestClient, None]:
    """Create a test client for the FastAPI app."""
    # Initialize council in test mode (no DB)
    council.initialize(pool=None)
    from fastapi.testclient import TestClient
    with TestClient(app) as client:
        yield client


@pytest.fixture
def mock_claude_adapter() -> MagicMock:
    """Mock Claude adapter for testing."""
    mock = AsyncMock()
    mock.generate.return_value = "Test response from Claude"
    return mock


@pytest.fixture
def mock_openai_adapter() -> MagicMock:
    """Mock OpenAI/Codex adapter for testing."""
    mock = AsyncMock()
    mock.generate.return_value = "Test response from Codex"
    return mock


@pytest.fixture
def sample_agent_config() -> dict:
    """Sample agent configuration for testing."""
    return {
        "id": "test-agent-1",
        "name": "Test Agent",
        "type": "claude",
        "model": "claude-opus-4-6",
        "system_prompt": "You are a helpful test assistant.",
        "capabilities": ["code_review", "analysis"],
    }


@pytest.fixture
def sample_session_config() -> dict:
    """Sample session configuration for testing."""
    return {
        "agents": ["claude", "codex"],
        "max_turns": 5,
        "timeout": 300,
        "task": "Review this code and suggest improvements."
    }
