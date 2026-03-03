"""
Task definitions for the CrewAI Research Agent system.

Defines one Task per agent per SPEC.md §3:
  - make_research_task: instructs the researcher to find and extract sources
  - make_analysis_task: instructs the analyst to extract key findings
  - make_writing_task:  instructs the writer to produce the final markdown report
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


def make_analysis_task(agent: Agent) -> Task:
    """Create the analysis task for the Research Analyst agent.

    Receives the research notes from the previous task via CrewAI's
    context passing mechanism.

    Args:
        agent: The Research Analyst agent that will execute this task.

    Returns:
        Task instructing the agent to extract 3-5 key findings from research notes.
    """
    return Task(
        description=(
            "You will receive raw research notes about: {topic}\n\n"
            "Your job is to:\n"
            "1. Remove duplicate information and noise\n"
            "2. Identify the 3-5 most important findings\n"
            "3. Back each finding with evidence from the sources\n"
            "4. Present findings as clear, concise bullet points"
        ),
        expected_output=(
            "A list of 3-5 key findings about {topic}, each as a concise bullet point "
            "with supporting evidence and the source it came from."
        ),
        agent=agent,
    )


def make_writing_task(agent: Agent) -> Task:
    """Create the writing task for the Technical Writer agent.

    The {filename} placeholder is filled at kickoff with a timestamped name
    so every report is uniquely identified per SPEC.md §2.

    Args:
        agent: The Technical Writer agent that will execute this task.

    Returns:
        Task instructing the agent to write and save the final markdown report.
    """
    return Task(
        description=(
            "You will receive key findings about: {topic}\n\n"
            "Write a professional markdown research report and save it as: {filename}\n\n"
            "The report must contain exactly these sections:\n"
            "# Research Report: {topic}\n"
            "## Executive Summary  (2-3 sentences)\n"
            "## Key Findings       (3-5 numbered points with evidence)\n"
            "## Sources            (bulleted list of URLs used)\n\n"
            "Use the file writer tool to save the report to the outputs/ directory."
        ),
        expected_output=(
            "A complete markdown report saved to outputs/{filename} with all four "
            "required sections: Title, Executive Summary, Key Findings, Sources."
        ),
        agent=agent,
    )
