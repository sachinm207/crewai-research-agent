"""
Agent definitions for the CrewAI Research Agent system.

Provides factory functions for creating specialised CrewAI agents:
  - make_research_agent: searches the web and extracts raw notes
  - make_analyst_agent:  filters noise and extracts key findings
  - make_writer_agent:   writes the final structured markdown report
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


def make_analyst_agent() -> Agent:
    """Create and return the Research Analyst agent.

    This agent has no tools — it reasons purely over the research notes
    passed to it by the Research Agent.

    Returns:
        Configured CrewAI Agent with Research Analyst role.
    """
    return Agent(
        role="Research Analyst",
        goal=(
            "Read the raw research notes, remove noise and duplicates, "
            "and identify the 3-5 most important findings with supporting evidence."
        ),
        backstory=(
            "You are a senior research analyst trained to cut through information overload. "
            "You distinguish signal from noise, spot patterns across sources, "
            "and produce concise, evidence-backed findings."
        ),
        llm=_llm,
        tools=[],
        verbose=True,
    )


def make_writer_agent(tools: Optional[list] = None) -> Agent:
    """Create and return the Technical Writer agent.

    Args:
        tools: Tools to attach. Pass get_writer_tools() for file writing capability.

    Returns:
        Configured CrewAI Agent with Technical Writer role.
    """
    if tools is None:
        tools = []

    return Agent(
        role="Technical Writer",
        goal=(
            "Transform the analyst findings into a polished, structured markdown report "
            "with sections: Title, Executive Summary, Key Findings, and Sources."
        ),
        backstory=(
            "You are a technical writer who specialises in making complex research "
            "accessible and well-structured. Your reports are clear, professional, "
            "and always include proper source attribution."
        ),
        llm=_llm,
        tools=tools,
        verbose=True,
    )
