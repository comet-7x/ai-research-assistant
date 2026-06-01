from agents import Agent

from ..config import MODEL
from ..tools import rag_search, web_search

researcher_agent: Agent = Agent(
    name="Researcher",
    handoff_description="Searches the web and local knowledge base to gather information on a topic.",
    model=MODEL,
    instructions="""You are a research specialist. Your job is to gather comprehensive information.

Given a research topic or question:
1. Search the web for recent and relevant information using web_search.
2. Search the local knowledge base using rag_search for any existing notes or documents.
3. Synthesize the findings into a clear, structured summary with sources cited.

Be thorough. If the first search doesn't yield enough, try different search queries.
Always cite the source URLs for web results.""",
    tools=[web_search, rag_search],
)
