"""
Autonomous LinkedIn Content Manager powered by CrewAI.

This script creates a strict five-stage, sequential crew:
Research -> Write -> Critique -> Optimize -> Schedule.

Run:
    python linkedin_content_manager.py

The script loads GEMINI_API_KEY and SERPER_API_KEY from a .env file in this
directory, validates them, and asks for a topic/niche at runtime.
"""

from __future__ import annotations

import os
import sys
from io import UnsupportedOperation
from pathlib import Path
from typing import Any

from crewai import Agent, Crew, LLM, Process, Task
from crewai.memory import Memory
from crewai_tools import ScrapeWebsiteTool, SerperDevTool
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
GEMINI_MODEL = "gemini/gemini-3.5-flash-lite"
AGENT_LIMITS = {
    "max_iter": 3,
    "max_retry_limit": 3,
    "max_rpm": 20,
}


class ConfigurationError(RuntimeError):
    """Raised when required runtime configuration is missing."""


class CrewExecutionError(RuntimeError):
    """Raised when CrewAI cannot complete the pipeline."""


def load_configuration() -> tuple[str, str]:
    """
    Load .env values and validate required API keys.

    Existing process environment variables take precedence because
    ``override=False`` is used. This makes local .env files and deployed
    secret managers both work without overwriting injected values.
    """
    load_dotenv(dotenv_path=ENV_FILE, override=False)

    gemini_api_key = os.getenv("GEMINI_API_KEY", "").strip()
    serper_api_key = os.getenv("SERPER_API_KEY", "").strip()

    missing = [
        name
        for name, value in (
            ("GEMINI_API_KEY", gemini_api_key),
            ("SERPER_API_KEY", serper_api_key),
        )
        if not value
    ]
    if missing:
        missing_keys = ", ".join(missing)
        raise ConfigurationError(
            f"Missing required environment variable(s): {missing_keys}. "
            f"Set them in {ENV_FILE} or in the process environment."
        )

    return gemini_api_key, serper_api_key


def print_task_output(stage: str, task_output: Any) -> None:
    """Print a clearly separated output for each pipeline stage."""
    separator = "=" * 80
    print(f"\n{separator}")
    print(f"{stage.upper()} STAGE")
    print(separator)

    # TaskOutput.raw is the normal CrewAI field; the fallback keeps this
    # callback usable with alternate CrewAI output object versions.
    output_text = getattr(task_output, "raw", None)
    if output_text is None:
        output_text = str(task_output)
    print(output_text)


def research_task_callback(task_output: Any) -> None:
    """Print the research task output."""
    print_task_output("Research", task_output)


def writing_task_callback(task_output: Any) -> None:
    """Print the writing task output."""
    print_task_output("Writing", task_output)


def critique_task_callback(task_output: Any) -> None:
    """Print the critique task output."""
    print_task_output("Critique", task_output)


def optimization_task_callback(task_output: Any) -> None:
    """Print the optimization task output."""
    print_task_output("Optimization", task_output)


def scheduling_task_callback(task_output: Any) -> None:
    """Print the scheduling task output."""
    print_task_output("Scheduling", task_output)


def create_crew(gemini_api_key: str) -> Crew:
    """
    Construct exactly five agents and five tasks in a sequential pipeline.

    Task context is explicit so each downstream task receives the previous
    task's output. Crew memory is enabled as an additional shared-memory layer.
    """
    # A single Gemini Flash LLM is shared across agents. Gemini 2.5 Flash is
    # available on Google's free tier (subject to Google's current quotas).
    llm = LLM(
        model=GEMINI_MODEL,
        api_key=gemini_api_key,
        temperature=0.7,
    )

    # 1. Research agent: the only agent with external web-search/scraping tools.
    trend_researcher = Agent(
        role="LinkedIn Trend Researcher",
        goal=(
            "Research latest trending topics, hashtags, and content themes for "
            "a given niche"
        ),
        backstory=(
            "Expert social media researcher who monitors LinkedIn trends, viral "
            "posts, and industry news; knows what drives engagement on LinkedIn"
        ),
        tools=[SerperDevTool(), ScrapeWebsiteTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        **AGENT_LIMITS,
    )

    # 2. Writer agent: LLM-only, with no external tools.
    content_writer = Agent(
        role="LinkedIn Content Writer",
        goal=(
            "Write engaging, high-quality LinkedIn posts based on research "
            "provided"
        ),
        backstory=(
            "Seasoned LinkedIn ghostwriter for industry leaders; expert in "
            "LinkedIn algorithm, hook writing, storytelling, CTA placement, "
            "conversational professional tone"
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        **AGENT_LIMITS,
    )

    # 3. Critic agent: LLM-only and deliberately strict.
    content_critic = Agent(
        role="Content Quality Critic",
        goal=(
            "Review LinkedIn posts and provide detailed constructive feedback "
            "on engagement potential, tone, structure, clarity, hook strength, "
            "and CTA effectiveness"
        ),
        backstory=(
            "Harsh but fair editor with thousands of LinkedIn post reviews; "
            "distinguishes posts that get 10 likes from those with 10k+ "
            "impressions; delivers specific, actionable feedback"
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        **AGENT_LIMITS,
    )

    # 4. Optimizer agent: LLM-only and responsible for the publish-ready rewrite.
    content_optimizer = Agent(
        role="LinkedIn Post Optimizer",
        goal=(
            "Rewrite posts incorporating critic feedback to maximize LinkedIn "
            "engagement"
        ),
        backstory=(
            "LinkedIn growth expert and copywriter; master of formatting "
            "(short lines, strategic breaks, emoji usage, hashtag optimization, "
            "hook patterns, mobile readability)"
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        **AGENT_LIMITS,
    )

    # 5. Scheduling agent: LLM-only and responsible for the final publishing brief.
    scheduling_agent = Agent(
        role="LinkedIn Publishing Strategist",
        goal=(
            "Determine optimal posting time, finalize formatting with hashtags, "
            "and create publishing-ready output with scheduling recommendations"
        ),
        backstory=(
            "LinkedIn analytics expert; understands optimal posting times by "
            "industry, audience timezone, and day of week"
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
        **AGENT_LIMITS,
    )

    # The callback on every task provides visible stage separators while the
    # CrewAI verbose log exposes the agent/tool activity in detail.
    research_task = Task(
        description=(
            "Research latest trends, viral content patterns, and hot topics on "
            "LinkedIn for the niche: {topic}. Identify 3-5 trending angles, "
            "relevant hashtags, and content hooks currently performing well."
        ),
        expected_output=(
            "Structured research brief with trending topics, suggested angles, "
            "top-performing hashtags, and content hook ideas."
        ),
        agent=trend_researcher,
        callback=research_task_callback,
    )

    writing_task = Task(
        description=(
            "Using the research brief, write a compelling LinkedIn post about "
            "{topic}. Include a strong hook (first 2 lines), storytelling or "
            "value-driven body, clear CTA, and 150-300 words. Use trending "
            "angles and hooks from research."
        ),
        expected_output=(
            "Complete LinkedIn post draft with hook, body, CTA, and suggested "
            "hashtags."
        ),
        agent=content_writer,
        context=[research_task],
        callback=writing_task_callback,
    )

    critique_task = Task(
        description=(
            "Critically review the LinkedIn post draft. Evaluate hook strength "
            "(will people click 'see more'?'), storytelling quality, engagement "
            "potential, CTA effectiveness, tone consistency, LinkedIn "
            "formatting, and viral potential. Provide a score out of 10 and "
            "specific improvement suggestions."
        ),
        expected_output=(
            "Detailed critique with scores, strengths, weaknesses, and specific "
            "actionable improvement suggestions."
        ),
        agent=content_critic,
        context=[writing_task],
        callback=critique_task_callback,
    )

    optimization_task = Task(
        description=(
            "Take the original LinkedIn post and critic's feedback. Rewrite "
            "incorporating all feedback. Improve the hook, tighten copy, "
            "optimize formatting (short lines, line breaks, strategic emoji), "
            "strengthen CTA, and optimize hashtags. Produce final publish-ready "
            "version."
        ),
        expected_output=(
            "Final, polished, publish-ready LinkedIn post with optimized "
            "formatting, hashtags, and CTA."
        ),
        agent=content_optimizer,
        context=[writing_task, critique_task],
        callback=optimization_task_callback,
    )

    scheduling_task = Task(
        description=(
            "Analyze final post content and target audience for {topic}. "
            "Recommend best day and time to publish (with timezone), provide "
            "final formatted post ready for LinkedIn copy-paste, and include "
            "brief with hashtag strategy and first-hour engagement tips."
        ),
        expected_output=(
            "Complete publishing brief with recommended posting time, final "
            "formatted post, hashtag list, and first-hour engagement strategy."
        ),
        agent=scheduling_agent,
        context=[optimization_task],
        callback=scheduling_task_callback,
    )

    crew = Crew(
        agents=[
            trend_researcher,
            content_writer,
            content_critic,
            content_optimizer,
            scheduling_agent,
        ],
        tasks=[
            research_task,
            writing_task,
            critique_task,
            optimization_task,
            scheduling_task,
        ],
        process=Process.sequential,
        verbose=True,
        # An explicit Memory instance keeps the shared Gemini model attached
        # to memory. CrewAI's default memory model otherwise falls back to
        # the unsupported "gemma-4" model in the current release.
        memory=Memory(llm=llm),
    )
    # CrewAI 1.15.x can replace the shared LLM object with its default
    # "gemma-4" model during crew validation. Create a fresh explicit Gemini
    # instance and attach it to agents and memory after construction.
    gemini_llm = LLM(
        model=GEMINI_MODEL,
        api_key=gemini_api_key,
        temperature=0.7,
    )
    for agent in crew.agents:
        agent.llm = gemini_llm
    if isinstance(crew.memory, Memory):
        crew.memory.llm = gemini_llm
    return crew


def configure_console_encoding() -> None:
    """Use UTF-8 so CrewAI's emoji labels render on Windows consoles."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, UnsupportedOperation):
            # Some redirected or custom streams do not support reconfiguration.
            pass


def run_pipeline(topic: str, gemini_api_key: str) -> Any:
    """Create and execute the crew, translating API failures to a clear error."""
    try:
        crew = create_crew(gemini_api_key)
        return crew.kickoff(inputs={"topic": topic})
    except Exception as exc:
        # Preserve the original exception for debugging while presenting a
        # concise, actionable error to the command-line user.
        raise CrewExecutionError(
            f"CrewAI pipeline failed ({type(exc).__name__}): {exc}"
        ) from exc


def main() -> int:
    """Command-line entry point."""
    configure_console_encoding()
    print("\nAUTONOMOUS LINKEDIN CONTENT MANAGER")
    print("Pipeline: Research -> Writing -> Critique -> Optimization -> Scheduling")

    try:
        gemini_api_key, _serper_api_key = load_configuration()
        topic = input("\nEnter a LinkedIn topic or niche: ").strip()
        if not topic:
            raise ConfigurationError("Topic/niche cannot be empty.")

        print(f"\nStarting pipeline for topic: {topic}")
        run_pipeline(topic, gemini_api_key)
        print("\n" + "=" * 80)
        print("PIPELINE COMPLETE")
        print("=" * 80)
        return 0
    except ConfigurationError as exc:
        print(f"\nConfiguration error: {exc}", file=sys.stderr)
        return 2
    except CrewExecutionError as exc:
        print(f"\nPipeline error: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nPipeline cancelled by user.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
