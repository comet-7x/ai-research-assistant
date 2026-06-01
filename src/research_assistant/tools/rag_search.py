from pathlib import Path

from agents import function_tool

KNOWLEDGE_BASE_DIR = Path(__file__).parent.parent.parent.parent / "knowledge_base"


def _search(query: str, top_k: int = 3, kb_dir: Path | None = None) -> str:
    """Core RAG search logic, separated for testability."""
    base = kb_dir if kb_dir is not None else KNOWLEDGE_BASE_DIR
    if not base.exists():
        return "Knowledge base directory not found."

    files = list(base.glob("**/*.md")) + list(base.glob("**/*.txt"))
    if not files:
        return "Knowledge base is empty. Add .md or .txt files to the knowledge_base/ directory."

    keywords = [kw.lower() for kw in query.split() if len(kw) > 2]
    matches: list[tuple[int, str, str]] = []

    for file in files:
        try:
            content = file.read_text(encoding="utf-8")
        except Exception:
            continue
        for para in [p.strip() for p in content.split("\n\n") if p.strip()]:
            score = sum(1 for kw in keywords if kw in para.lower())
            if score > 0:
                matches.append((score, file.name, para))

    if not matches:
        return f"No relevant content found in knowledge base for: {query}"

    matches.sort(key=lambda x: x[0], reverse=True)
    return "\n\n---\n\n".join(f"[Source: {fn}]\n{para}" for _, fn, para in matches[:top_k])


@function_tool
def rag_search(query: str, top_k: int = 3) -> str:
    """Search the local knowledge base for relevant information.

    Reads all .md and .txt files in the knowledge_base directory,
    finds paragraphs containing the query keywords, and returns the
    most relevant excerpts.

    Args:
        query: Keywords or question to search for.
        top_k: Maximum number of matching excerpts to return (default 3).
    """
    return _search(query, top_k)
