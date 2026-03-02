"""
Smoke tests for agent definitions.

Verifies each agent instantiates correctly with the expected role, goal,
and tool configuration — without making any real API calls.
"""

from src.agents import make_research_agent


class TestResearchAgent:
    """Smoke tests for the Web Researcher agent."""

    def test_role(self):
        """Agent role must match SPEC.md §3 exactly."""
        agent = make_research_agent()
        assert agent.role == "Web Researcher"

    def test_goal_mentions_source_count(self):
        """Goal must specify finding 5-7 sources as per SPEC.md §3."""
        agent = make_research_agent()
        assert "5-7" in agent.goal

    def test_no_tools_by_default(self):
        """Agent has no tools by default — tools are attached separately."""
        agent = make_research_agent()
        assert agent.tools == []

    def test_independent_tool_lists(self):
        """Two agents must not share the same tools list instance."""
        agent1 = make_research_agent()
        agent2 = make_research_agent()
        assert agent1.tools is not agent2.tools
