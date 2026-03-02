"""
Tool definitions for the CrewAI Research Agent system.

Provides factory functions for instantiating CrewAI tools per SPEC.md §4.
Tools are added incrementally alongside the agents that use them.
"""

from crewai_tools import ScrapeWebsiteTool, SerperDevTool


def get_research_tools() -> list:
    """Return tools for the Web Researcher agent.

    Returns:
        List containing SerperDevTool (web search) and ScrapeWebsiteTool (page reader).
    """
    return [
        SerperDevTool(),
        ScrapeWebsiteTool(),
    ]
