"""
Shared pytest fixtures for the test suite.

Fixtures defined here are automatically available to all test files
without needing to import them — pytest injects them by name.
"""

import pytest

from src.agents import make_analyst_agent, make_research_agent
from src.tools import get_research_tools


@pytest.fixture
def research_agent():
    """Provide a Research Agent instance without tools."""
    return make_research_agent()


@pytest.fixture
def research_agent_with_tools():
    """Provide a Research Agent instance with all tools attached."""
    return make_research_agent(tools=get_research_tools())


@pytest.fixture
def analyst_agent():
    """Provide an Analyst Agent instance."""
    return make_analyst_agent()
