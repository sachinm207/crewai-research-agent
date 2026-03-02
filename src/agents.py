"""
Agent definitions for the CrewAI Research Agent system.

Provides factory functions for creating specialised CrewAI agents:
  - make_research_agent: searches the web and extracts raw notes
"""

import os
from typing import Optional

from crewai import Agent, LLM
from dotenv import load_dotenv

# Load API keys from .env at import time
load_dotenv()

# Module-level singleton — one LLM instance shared across all agent factories
# to avoid opening multiple connections for the same model config
_llm = LLM(
    model="deepseek/deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    # DeepSeek requires the /v1 suffix; omitting it returns a 404
    base_url="https://api.deepseek.com/v1",
)


def make_research_agent(tools: Optional[list] = None) -> Agent:
    """Create and return the Web Researcher agent.

    Args:
        tools: Tools to attach to the agent. Defaults to an empty list.

    Returns:
        Configured CrewAI Agent with Web Researcher role.
    """
    if tools is None:
        tools = []

    return Agent(
        role="Web Researcher",
        goal=(
            "Find 5-7 credible web sources on the given topic "
            "and extract raw content as bullet-point notes with source URLs."
        ),
        backstory=(
            "You are a meticulous web researcher with years of experience "
            "finding reliable, authoritative sources. You always note the URL "
            "alongside every fact you extract, and you never fabricate information."
        ),
        llm=_llm,
        tools=tools,
        verbose=True,
    )
