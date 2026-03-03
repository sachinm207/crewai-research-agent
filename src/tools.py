"""
Tool definitions for the CrewAI Research Agent system.

Provides factory functions for instantiating CrewAI tools per SPEC.md §4:
  - get_research_tools: SerperDevTool + ScrapeWebsiteTool for the Research Agent
  - get_writer_tools:   FileWriterTool for the Writer Agent
"""

from crewai_tools import FileWriterTool, ScrapeWebsiteTool, SerperDevTool


def get_research_tools() -> list:
    """Return tools for the Web Researcher agent.

    Returns:
        List containing SerperDevTool (web search) and ScrapeWebsiteTool (page reader).
    """
    return [
        SerperDevTool(),
        ScrapeWebsiteTool(),
    ]


def get_writer_tools() -> list:
    """Return tools for the Technical Writer agent.

    Returns:
        List containing a FileWriterTool scoped to the outputs/ directory.
    """
    return [
        # Scoped to outputs/ so reports never land outside the designated folder
        FileWriterTool(directory="outputs"),
    ]
