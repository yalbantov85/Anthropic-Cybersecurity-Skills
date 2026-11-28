"""Execute a short student program for the learning UI.

Student source is parsed, rejected when it leaves the lesson subset, then
written to a scratch file and run in a separate interpreter. Nothing is
passed through a shell.
"""

import ast
import subprocess
import sys
import tempfile
from pathlib import Path

HARNESS = Path(__file__).with_name("harness.py")
MAX_SOURCE_CHARS = 4000
MAX_OUTPUT_CHARS = 8000
DEFAULT_TIMEOUT_SECONDS = 2

BANNED_NAMES = {
    "eval",
    "exec",
    "open",
    "compile",
    "__import__",
    "input",
    "breakpoint",
    "getattr",
    "setattr",
    "delattr",
    "globals",
    "locals",
    "vars",
    "dir",
    "help",
    "exit",
    "quit",
    "memoryview",
    "classmethod",
    "staticmethod",
    "property",
    "super",
}

BANNED_NODES = (
    ast.Import,
    ast.ImportFrom,
    ast.Global,
    ast.Nonlocal,
    ast.ClassDef,
    ast.AsyncFunctionDef,
    ast.AsyncFor,
    ast.AsyncWith,
    ast.With,
    ast.Try,
    ast.Raise,
    ast.Delete,
    ast.Await,
    ast.Yield,
    ast.YieldFrom,
    ast.Lambda,
)


def validate_source(source):
    """Return an error string, or None when the source is allowed."""
    if not isinstance(source, str):
        return "Send the program as text."
    if len(source) > MAX_SOURCE_CHARS:
        return "That program is too long for these lessons."
    if source.strip() == "":
        return "Write a few lines first."
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        line = f" on line {exc.lineno}" if exc.lineno else ""
        return f"Syntax error{line}: {exc.msg}"

    for node in ast.walk(tree):
        if isinstance(node, BANNED_NODES):
            return (
                "These lessons run everyday Python: names, print, lists, "
                "if, for, while, and def."
            )
        if isinstance(node, ast.Name) and (
            node.id in BANNED_NAMES or node.id.startswith("_")
        ):
            return f"`{node.id}` is not available in these lessons."
        if isinstance(node, ast.Attribute) and (
            node.attr in BANNED_NAMES or node.attr.startswith("_")
        ):
            return f"`.{node.attr}` is not available in these lessons."
    return None


def _clip(text):
    if len(text) <= MAX_OUTPUT_CHARS:
        return text
    return text[:MAX_OUTPUT_CHARS] + "\n… output clipped\n"


def run_python(source, timeout=DEFAULT_TIMEOUT_SECONDS):
    """Run source. Returns a dict with ok, stdout, stderr, and timed_out."""
    error = validate_source(source)
    if error:
        return {"ok": False, "stdout": "", "stderr": error + "\n", "timed_out": False}

    with tempfile.TemporaryDirectory(prefix="pylab-") as tmp:
        student = Path(tmp) / "student.py"
        student.write_text(source, encoding="utf-8")
        try:
            completed = subprocess.run(
                [sys.executable, "-I", str(HARNESS), str(student)],
                cwd=tmp,
                capture_output=True,
                text=True,
                timeout=timeout,
                env={
                    "PATH": "/usr/bin:/bin",
                    "PYTHONDONTWRITEBYTECODE": "1",
                    "PYTHONNOUSERSITE": "1",
                    "PYTHONSAFEPATH": "1",
                },
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            stdout = exc.stdout or ""
            stderr = exc.stderr or ""
            if isinstance(stdout, bytes):
                stdout = stdout.decode("utf-8", "replace")
            if isinstance(stderr, bytes):
                stderr = stderr.decode("utf-8", "replace")
            return {
                "ok": False,
                "stdout": _clip(stdout),
                "stderr": _clip(stderr + "That ran too long. Check for an infinite loop.\n"),
                "timed_out": True,
            }

    stderr = completed.stderr
    if completed.returncode != 0 and stderr.strip() == "":
        stderr = f"Python stopped with status {completed.returncode}.\n"
    return {
        "ok": completed.returncode == 0,
        "stdout": _clip(completed.stdout),
        "stderr": _clip(stderr),
        "timed_out": False,
    }


def outputs_match(actual, expected):
    return actual.replace("\r\n", "\n").strip() == expected.replace("\r\n", "\n").strip()
