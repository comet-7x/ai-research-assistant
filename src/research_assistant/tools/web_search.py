from agents import function_tool
from duckduckgo_search import DDGS


@function_tool
def web_search(query: str, max_results: int = 5) -> str:
    """Search the web using DuckDuckGo and return a summary of results.

    Args:
        query: The search query string.
        max_results: Maximum number of results to return (default 5).
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))

        if not results:
            return f"No results found for: {query}"

        formatted = []
        for i, r in enumerate(results, 1):
            formatted.append(f"[{i}] {r['title']}\n{r['href']}\n{r['body']}")

        return "\n\n".join(formatted)
    except Exception as e:
        return f"Search failed: {e}"
