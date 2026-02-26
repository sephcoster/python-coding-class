"""Base classes and section constructors for lessons."""


# ── Section constructors ────────────────────────────────────────────────

def text(content: str) -> dict:
    """Paragraph text. Supports `backtick` → <code> and **bold** → <strong>."""
    return {'type': 'text', 'content': content}


def heading(text_str: str) -> dict:
    """Section heading rendered as <h3>."""
    return {'type': 'heading', 'text': text_str}


def comparison(scratch: list, python_code: str, category: str = 'operators', note: str = '') -> dict:
    """Side-by-side Scratch block(s) and Python code."""
    return {
        'type': 'comparison',
        'scratch': scratch,
        'python': python_code,
        'category': category,
        'note': note,
    }


def code_example(source: str, output: str = '', label: str = '') -> dict:
    """Dark code box with optional output box and label."""
    return {
        'type': 'code',
        'code': source,
        'output': output,
        'label': label,
    }


def callout(content: str, level: str = 'info') -> dict:
    """Colored callout box. level: 'info' | 'tip' | 'warning'"""
    return {'type': 'callout', 'content': content, 'level': level}


# ── Exercise ────────────────────────────────────────────────────────────

class Exercise:
    def __init__(
        self,
        number: int,
        title: str,
        description: str,
        hint: str,
        solution: str,
        starter_code: str = '',
        check_output_contains: list = None,
        check_code_contains: list = None,
        mock_inputs: list = None,
        run_only: bool = False,
    ):
        self.number = number
        self.title = title
        self.description = description
        self.hint = hint
        self.solution = solution
        self.starter_code = starter_code
        self.check_output_contains = check_output_contains or []
        self.check_code_contains = check_code_contains or []
        self.mock_inputs = mock_inputs or []
        self.run_only = run_only

    def to_dict(self) -> dict:
        return {
            'number': self.number,
            'title': self.title,
            'description': self.description,
            'hint': self.hint,
            'solution': self.solution,
            'starter_code': self.starter_code,
            'check_output_contains': self.check_output_contains,
            'check_code_contains': self.check_code_contains,
            'mock_inputs': self.mock_inputs,
            'run_only': self.run_only,
        }


# ── Lesson base ─────────────────────────────────────────────────────────

class Lesson:
    number: int = 0
    title: str = ''
    tagline: str = ''
    objectives: list = []
    exercises: list = []

    def sections(self) -> list:
        """Override in subclasses to return lesson theory as a list of section dicts."""
        return []
