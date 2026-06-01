"""Unit tests for tool logic (no LLM calls required)."""

import textwrap
from pathlib import Path


class TestCodeInterpreter:
    def test_basic_output(self):
        from research_assistant.tools.code_interpreter import _execute

        result = _execute("print(1 + 1)")
        assert "2" in result

    def test_syntax_error_captured(self):
        from research_assistant.tools.code_interpreter import _execute

        result = _execute("def bad syntax(")
        assert "stderr" in result.lower() or "error" in result.lower()

    def test_timeout(self):
        from research_assistant.tools.code_interpreter import _execute

        result = _execute("import time; time.sleep(999)")
        assert "timed out" in result.lower()

    def test_no_output(self):
        from research_assistant.tools.code_interpreter import _execute

        result = _execute("x = 1 + 1")
        assert result == "(no output)"


class TestShell:
    def test_basic_command(self):
        from research_assistant.tools.shell import _run

        result = _run("echo hello")
        assert "hello" in result

    def test_blocked_rm_rf(self):
        from research_assistant.tools.shell import _run

        result = _run("rm -rf /tmp/test")
        assert "blocked" in result.lower()

    def test_blocked_shutdown(self):
        from research_assistant.tools.shell import _run

        result = _run("shutdown now")
        assert "blocked" in result.lower()

    def test_blocked_case_insensitive(self):
        from research_assistant.tools.shell import _run

        result = _run("SHUTDOWN -h now")
        assert "blocked" in result.lower()

    def test_exit_code_captured(self):
        from research_assistant.tools.shell import _run

        result = _run("exit 1")
        assert "exit code" in result.lower()


class TestRagSearch:
    def test_empty_knowledge_base(self, tmp_path: Path):
        from research_assistant.tools.rag_search import _search

        result = _search("anything", kb_dir=tmp_path)
        assert "empty" in result.lower()

    def test_finds_matching_content(self, tmp_path: Path):
        from research_assistant.tools.rag_search import _search

        (tmp_path / "notes.md").write_text(
            textwrap.dedent("""\
                PostgreSQL is a powerful relational database.

                It supports ACID transactions and complex queries.
            """)
        )
        result = _search("PostgreSQL database", kb_dir=tmp_path)
        assert "postgresql" in result.lower()

    def test_no_match_returns_message(self, tmp_path: Path):
        from research_assistant.tools.rag_search import _search

        (tmp_path / "notes.md").write_text("Python is great for data science.")
        result = _search("quantum computing blockchain", kb_dir=tmp_path)
        assert "no relevant" in result.lower()

    def test_top_k_limits_results(self, tmp_path: Path):
        from research_assistant.tools.rag_search import _search

        content = "\n\n".join(f"Python paragraph number {i}." for i in range(10))
        (tmp_path / "notes.md").write_text(content)
        result = _search("python", top_k=2, kb_dir=tmp_path)
        assert result.count("[Source:") <= 2
