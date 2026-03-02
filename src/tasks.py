"""
Task definitions for the CrewAI Research Agent system.

Defines one Task per agent per SPEC.md §3.
Tasks are added incrementally as agents are introduced.
"""

from crewai import Agent, Task


def make_research_task(agent: Agent) -> Task:
    """Create the research task for the Web Researcher agent.

    The {topic} placeholder is filled at crew kickoff via inputs dict.

    Args:
        agent: The Web Researcher agent that will execute this task.

    Returns:
        Task instructing the agent to find and extract content from 5-7 sources.
    """
    return Task(
        description=(
            "Research the following topic thoroughly: {topic}\n\n"
            "Search the web and find 5-7 credible, authoritative sources.\n"
            "For each source, extract the key facts as bullet points and note the URL.\n"
            "Focus on recent, reliable information. Do not fabricate any facts."
        ),
        expected_output=(
            "A structured list of bullet-point notes covering the key facts about {topic}, "
            "each accompanied by the source URL. Minimum 5 sources."
        ),
        agent=agent,
    )
