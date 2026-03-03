"""
Entry point for the CrewAI Research Agent system.

Assembles the full three-agent crew and runs the research pipeline.

Usage:
    python main.py --topic "your research topic"
"""

import argparse
from datetime import datetime

from crewai import Crew, Process

from src.agents import make_analyst_agent, make_research_agent, make_writer_agent
from src.tasks import make_analysis_task, make_research_task, make_writing_task
from src.tools import get_research_tools, get_writer_tools


def build_crew() -> Crew:
    """Assemble the full three-agent research crew.

    Returns:
        Configured Crew with Research, Analyst, and Writer agents.
    """
    research_agent = make_research_agent(tools=get_research_tools())
    analyst_agent = make_analyst_agent()
    writer_agent = make_writer_agent(tools=get_writer_tools())

    research_task = make_research_task(agent=research_agent)
    analysis_task = make_analysis_task(agent=analyst_agent)
    writing_task = make_writing_task(agent=writer_agent)

    return Crew(
        agents=[research_agent, analyst_agent, writer_agent],
        tasks=[research_task, analysis_task, writing_task],
        process=Process.sequential,
        verbose=True,
    )


def main() -> None:
    """Parse CLI arguments and run the research pipeline."""
    parser = argparse.ArgumentParser(description="AI-powered research agent")
    parser.add_argument("--topic", required=True, help="Topic to research")
    args = parser.parse_args()

    # Generate timestamped filename so each run produces a unique report
    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

    print(f"\n Starting research on: {args.topic}")
    print(f" Report will be saved to: outputs/{filename}\n")

    crew = build_crew()
    crew.kickoff(inputs={"topic": args.topic, "filename": filename})

    print(f"\n Report saved to: outputs/{filename}\n")


if __name__ == "__main__":
    main()
