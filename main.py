"""
Entry point for the CrewAI Research Agent system.

Assembles the full three-agent crew and runs the research pipeline.
Tracing is enabled via Langfuse when LANGFUSE_PUBLIC_KEY is present in .env.

Usage:
    python main.py --topic "your research topic"
"""

import argparse
import os
from datetime import datetime

from crewai import Crew, Process
from dotenv import load_dotenv

from src.agents import make_analyst_agent, make_research_agent, make_writer_agent
from src.tasks import make_analysis_task, make_research_task, make_writing_task
from src.tools import get_research_tools, get_writer_tools

load_dotenv()


def _get_langfuse():
    """Return a Langfuse client if keys are configured, otherwise None.

    Tracing is optional — the pipeline runs normally when keys are absent.

    Returns:
        Langfuse client instance, or None if keys are not set.
    """
    if not os.getenv("LANGFUSE_PUBLIC_KEY"):
        print(" Langfuse keys not found in .env — tracing disabled.")
        return None

    from langfuse import Langfuse

    print(" Langfuse tracing enabled — traces visible at cloud.langfuse.com")
    return Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com"),
    )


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

    langfuse = _get_langfuse()

    # Generate timestamped filename so each run produces a unique report
    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

    print(f"\n Starting research on: {args.topic}")
    print(f" Report will be saved to: outputs/{filename}\n")

    crew = build_crew()

    if langfuse:
        # as_type="agent" marks this as an agentic pipeline run in Langfuse UI
        with langfuse.start_as_current_observation(
            name="research-pipeline",
            as_type="agent",
            input={"topic": args.topic},
        ):
            crew.kickoff(inputs={"topic": args.topic, "filename": filename})
            langfuse.update_current_span(output={"report": f"outputs/{filename}"})
        # Flush ensures all traces are sent before the process exits
        langfuse.flush()
    else:
        crew.kickoff(inputs={"topic": args.topic, "filename": filename})

    print(f"\n Report saved to: outputs/{filename}\n")


if __name__ == "__main__":
    main()
