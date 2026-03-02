"""
Entry point for the CrewAI Research Agent system.

Assembles the agent crew and runs the research pipeline.

Usage:
    python main.py --topic "your research topic"
"""

import argparse

from crewai import Crew, Process

from src.agents import make_research_agent
from src.tasks import make_research_task
from src.tools import get_research_tools


def build_crew(topic: str) -> Crew:
    """Assemble the research crew for a given topic.

    Args:
        topic: The research topic to investigate.

    Returns:
        Configured Crew ready to kickoff.
    """
    research_agent = make_research_agent(tools=get_research_tools())
    research_task = make_research_task(agent=research_agent)

    return Crew(
        agents=[research_agent],
        tasks=[research_task],
        process=Process.sequential,
        verbose=True,
    )


def main() -> None:
    """Parse CLI arguments and run the research crew."""
    parser = argparse.ArgumentParser(description="AI-powered research agent")
    parser.add_argument("--topic", required=True, help="Topic to research")
    args = parser.parse_args()

    print(f"\n Starting research on: {args.topic}\n")

    crew = build_crew(topic=args.topic)
    result = crew.kickoff(inputs={"topic": args.topic})

    print("\n===== RESEARCH RESULTS =====\n")
    print(result)


if __name__ == "__main__":
    main()
