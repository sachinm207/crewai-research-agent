"""
Smoke tests for agent definitions.

Verifies each agent instantiates correctly with the expected role, goal,
and tool configuration — without making any real API calls.

Research Agent tests use no fixtures (plain instantiation).
Analyst Agent tests use pytest fixtures from conftest.py — notice the difference.
"""

from src.agents import make_research_agent


class TestResearchAgent:
    """Smoke tests for the Web Researcher agent.

    No fixtures used here — each test creates its own agent instance.
    Compare with TestAnalystAgent below to see how fixtures simplify things.
    """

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


class TestAnalystAgent:
    """Smoke tests for the Research Analyst agent.

    Uses the analyst_agent fixture from conftest.py — pytest injects it
    automatically. No manual instantiation needed in each test method.
    """

    def test_role(self, analyst_agent):
        """Agent role must match SPEC.md §3 exactly."""
        assert analyst_agent.role == "Research Analyst"

    def test_goal_mentions_finding_count(self, analyst_agent):
        """Goal must specify extracting 3-5 findings as per SPEC.md §3."""
        assert "3-5" in analyst_agent.goal

    def test_has_no_tools(self, analyst_agent):
        """Analyst must have no tools — pure reasoning per SPEC.md §3."""
        assert analyst_agent.tools == []
