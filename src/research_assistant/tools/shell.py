import subprocess

from agents import RunContextWrapper, function_tool

_BLOCKED_PATTERNS = [
    "rm -rf",
    "rm -r /",
    "dd if=",
    "mkfs",
    ":(){:|:&};:",
    "chmod -R 777 /",
    "> /dev/sda",
    "shutdown",
    "reboot",
    "halt",
    "poweroff",
]

_TIMEOUT_SECONDS = 30


def _run(command: str) -> str:
    """Core shell execution logic, separated for testability."""
    lower_cmd = command.lower().strip()
    for pattern in _BLOCKED_PATTERNS:
        if pattern in lower_cmd:
            return f"Blocked: command contains dangerous pattern '{pattern}'."

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=_TIMEOUT_SECONDS,
        )
        parts = []
        if result.stdout:
            parts.append(result.stdout)
        if result.stderr:
            parts.append(f"[stderr]\n{result.stderr}")
        if result.returncode != 0:
            parts.append(f"[exit code: {result.returncode}]")
        return "\n".join(parts) if parts else "(no output)"
    except subprocess.TimeoutExpired:
        return f"Command timed out after {_TIMEOUT_SECONDS} seconds."
    except Exception as e:
        return f"Shell error: {e}"


@function_tool
def shell(ctx: RunContextWrapper[None], command: str) -> str:
    """Execute a shell command and return the output.

    Dangerous commands (rm -rf, dd, mkfs, etc.) are blocked.
    Commands are run with a 30-second timeout.

    Args:
        command: The shell command to execute.
    """
    return _run(command)
