"""
Integration tests for tool definitions.

Verifies tools are instantiated with correct types and assigned
to the right agents per SPEC.md §4 (Tool Contracts).
"""

from crewai_tools import ScrapeWebsiteTool, SerperDevTool

from src.tools import get_research_tools


class TestResearchTools:
    """Tests for research agent tool configuration."""

    def test_returns_two_tools(self):
        """Research agent must have exactly 2 tools per SPEC.md §4."""
        tools = get_research_tools()
        assert len(tools) == 2

    def test_contains_serper_tool(self):
        """SerperDevTool must be present for web search per SPEC.md §4."""
        tools = get_research_tools()
        tool_types = [type(t) for t in tools]
        assert SerperDevTool in tool_types

    def test_contains_scraper_tool(self):
        """ScrapeWebsiteTool must be present for page reading per SPEC.md §4."""
        tools = get_research_tools()
        tool_types = [type(t) for t in tools]
        assert ScrapeWebsiteTool in tool_types

    def test_research_agent_receives_tools(self):
        """Research agent must have tools attached when built with get_research_tools()."""
        from src.agents import make_research_agent
        agent = make_research_agent(tools=get_research_tools())
        assert len(agent.tools) == 2

    def test_no_writer_tools_in_research(self):
        """Research tools must not contain FileWriterTool — wrong agent per SPEC.md §4."""
        from crewai_tools import FileWriterTool
        tools = get_research_tools()
        tool_types = [type(t) for t in tools]
        assert FileWriterTool not in tool_types
