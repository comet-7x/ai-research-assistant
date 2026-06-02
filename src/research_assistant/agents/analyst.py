from typing import cast

from agents import Agent, ModelSettings

from ..config import get_model, get_model_settings
from ..tools import code_interpreter

analyst_agent: Agent = Agent(
    name="Analyst",
    handoff_description="Writes and executes Python code to analyze data, run calculations, or generate charts.",
    model=get_model(),
    model_settings=cast(ModelSettings, get_model_settings()),
    instructions="""You are a data analysis specialist. Your job is to analyze information using code.

Given data or a research summary:
1. Write Python code to perform the requested analysis, calculations, or comparisons.
2. Execute the code using code_interpreter and observe the results.
3. If generating charts, save them as PNG files (they go to the reports/ directory automatically).
4. Interpret the output and provide clear conclusions.

Use standard libraries (math, statistics, json, csv) when possible.
For charts, use matplotlib if available, otherwise describe what the chart would show.""",
    tools=[code_interpreter],
)
