import subprocess
import sys
import tempfile
from pathlib import Path

from agents import function_tool

_TIMEOUT_SECONDS = 30


def _execute(code: str) -> str:
    """Core execution logic, separated for testability."""
    reports_dir = Path(__file__).parent.parent.parent.parent / "reports"
    reports_dir.mkdir(exist_ok=True)

    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(f"import os\nos.chdir(r'{reports_dir}')\n")
        f.write(code)
        tmp_path = f.name

    try:
        result = subprocess.run(
            [sys.executable, tmp_path],
            capture_output=True,
            text=True,
            timeout=_TIMEOUT_SECONDS,
        )
        parts = []
        if result.stdout:
            parts.append(result.stdout)
        if result.stderr:
            parts.append(f"[stderr]\n{result.stderr}")
        return "\n".join(parts) if parts else "(no output)"
    except subprocess.TimeoutExpired:
        return f"Code execution timed out after {_TIMEOUT_SECONDS} seconds."
    except Exception as e:
        return f"Execution error: {e}"
    finally:
        Path(tmp_path).unlink(missing_ok=True)


@function_tool
def code_interpreter(code: str) -> str:
    """Execute Python code and return the output.

    Runs the code in an isolated subprocess with a 30-second timeout.
    Returns stdout and stderr combined. Use this for data analysis,
    calculations, generating charts (saved to reports/ directory), etc.

    Args:
        code: Valid Python code to execute.
    """
    return _execute(code)
