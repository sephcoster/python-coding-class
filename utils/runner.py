"""Safe code execution with stdout capture."""

import sys
import io
import traceback
from dataclasses import dataclass, field


@dataclass
class RunResult:
    output: str = ""
    error: str = ""
    success: bool = False


def run_code(code: str, mock_inputs: list = None) -> RunResult:
    """
    Execute user-submitted code, capturing stdout.
    mock_inputs: list of strings to feed as input() responses.
    """
    input_iter = iter(mock_inputs or [])

    def fake_input(prompt=""):
        try:
            val = next(input_iter)
            print(f"{prompt}{val}")  # echo so output makes sense
            return val
        except StopIteration:
            return ""

    old_stdout = sys.stdout
    sys.stdout = io.StringIO()

    namespace = {"input": fake_input}

    result = RunResult()
    try:
        exec(compile(code, "<student_code>", "exec"), namespace)
        result.success = True
    except SystemExit:
        result.success = True
    except Exception:
        raw = traceback.format_exc()
        # Extract just the useful parts: the line reference and error message
        lines = raw.strip().split("\n")
        kept = []
        for line in lines:
            # Skip the outer exec/compile frames and the Traceback header
            if line.startswith("Traceback"):
                continue
            if 'exec(compile' in line or 'run_code' in line:
                continue
            # Skip caret/tilde decorator lines (Python 3.11+ underline markers)
            stripped = line.strip()
            if stripped and all(c in "^~" for c in stripped):
                continue
            kept.append(line)
        result.error = "\n".join(kept).strip()
    finally:
        result.output = sys.stdout.getvalue()
        sys.stdout = old_stdout

    return result


def check_output_contains(result: RunResult, expected_fragments: list) -> tuple:
    """
    Returns (passed: bool, message: str).
    Checks that each fragment appears somewhere in the output (case-insensitive).
    """
    if not result.success:
        return False, f"Your code had an error:\n{result.error}"

    output_lower = result.output.lower()
    for fragment in expected_fragments:
        if fragment.lower() not in output_lower:
            return False, (
                f"Your code ran, but the output didn't include \"{fragment}\".\n"
                f"  Your output was: {result.output.strip()!r}"
            )
    return True, "Looks great!"


def check_code_contains(code: str, patterns: list) -> tuple:
    """Check that the student's code contains certain keywords/patterns."""
    code_lower = code.lower()
    for pattern in patterns:
        if pattern.lower() not in code_lower:
            return False, f"Make sure your code uses \"{pattern}\"."
    return True, "Good use of the right concepts!"
