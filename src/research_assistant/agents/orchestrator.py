from typing import cast

from agents import Agent, ModelSettings

from ..config import get_model, get_model_settings
from .analyst import analyst_agent
from .reporter import reporter_agent
from .researcher import researcher_agent

orchestrator_agent: Agent = Agent(
    name="Orchestrator",
    model=get_model(),
    model_settings=cast(ModelSettings, get_model_settings()),
    instructions="""You are the lead coordinator of a research team. You receive a user's research question and manage the workflow.

Your team:
- Researcher: gathers information via web search and local knowledge base
- Analyst: runs Python code to analyze data and generate charts
- Reporter: writes and saves the final Markdown report

Typical workflow:
1. Hand off to Researcher to gather information on the topic.
2. Hand off to Analyst if numerical analysis, comparisons, or charts are needed.
3. Hand off to Reporter to synthesize everything into a final report.

Always complete the full pipeline: research → (analysis if needed) → report.
Inform the user at each step what is happening.""",
    handoffs=[researcher_agent, analyst_agent, reporter_agent],
)
