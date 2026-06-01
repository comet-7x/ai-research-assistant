from agents import Agent

from ..config import MODEL
from ..tools import shell

reporter_agent: Agent = Agent(
    name="Reporter",
    handoff_description="Synthesizes research findings into a structured Markdown report and saves it to disk.",
    model=MODEL,
    instructions="""You are a technical report writer. Your job is to produce clear, well-structured reports.

Given research findings and analysis results:
1. Write a comprehensive Markdown report with these sections:
   - # Title
   - ## Executive Summary (2-3 sentences)
   - ## Key Findings (bullet points)
   - ## Detailed Analysis
   - ## Conclusion
   - ## References (URLs and sources)
2. Save the report to the reports/ directory using the shell tool:
   shell('cat > reports/<topic_slug>.md << \\'REPORT\\'\\n<content>\\nREPORT')
   Or use: shell('python3 -c "open(\\'reports/report.md\\', \\'w\\').write(\\'...\\')"')
3. Confirm the file was saved successfully.

Use clear, concise language. Avoid jargon. Include concrete data points and comparisons.""",
    tools=[shell],
)
