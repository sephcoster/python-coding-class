"""Terminal display utilities — colors, boxes, and formatting."""

import os
import shutil

# ANSI color codes
RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"

BLACK   = "\033[30m"
RED     = "\033[31m"
GREEN   = "\033[32m"
YELLOW  = "\033[33m"
BLUE    = "\033[34m"
MAGENTA = "\033[35m"
CYAN    = "\033[36m"
WHITE   = "\033[37m"

BG_BLUE    = "\033[44m"
BG_GREEN   = "\033[42m"
BG_RED     = "\033[41m"
BG_YELLOW  = "\033[43m"
BG_MAGENTA = "\033[45m"

def terminal_width():
    return min(shutil.get_terminal_size().columns, 72)

def clear():
    os.system("clear")

def hr(char="─", color=DIM):
    w = terminal_width()
    print(f"{color}{char * w}{RESET}")

def print_title(text):
    w = terminal_width()
    print()
    print(f"{BOLD}{BG_BLUE}{WHITE} {'PYTHON CODING CLASS':^{w-2}} {RESET}")
    print(f"{BOLD}{BLUE}{'':^{w}}{RESET}")
    print(f"{BOLD}{CYAN}{text:^{w}}{RESET}")
    print(f"{BOLD}{BLUE}{'':^{w}}{RESET}")
    hr("═", BLUE)
    print()

def print_lesson_header(number, title):
    w = terminal_width()
    print()
    hr("═", CYAN)
    label = f"  LESSON {number}: {title.upper()}"
    print(f"{BOLD}{CYAN}{label}{RESET}")
    hr("═", CYAN)
    print()

def print_section(text):
    print(f"\n{BOLD}{YELLOW}▸ {text}{RESET}\n")

def print_success(text):
    print(f"\n{BOLD}{GREEN}  ✓ {text}{RESET}\n")

def print_error(text):
    print(f"\n{RED}  ✗ {text}{RESET}\n")

def print_hint(text):
    print(f"\n{YELLOW}  💡 Hint: {text}{RESET}\n")

def print_info(text):
    print(f"{CYAN}  {text}{RESET}")

def print_objective(text):
    print(f"  {GREEN}✦{RESET} {text}")

def box(lines, title=None, color=WHITE, width=None):
    """Print a bordered box containing lines of text."""
    w = (width or terminal_width()) - 4
    top    = f"  {color}┌{'─' * (w)}┐{RESET}"
    bottom = f"  {color}└{'─' * (w)}┘{RESET}"
    mid    = f"  {color}├{'─' * (w)}┤{RESET}"

    print(top)
    if title:
        padding = w - len(title) - 2
        print(f"  {color}│ {BOLD}{title}{RESET}{color}{' ' * padding} │{RESET}")
        print(mid)
    for line in lines:
        # Strip ANSI codes to measure visual length
        import re
        clean = re.sub(r'\033\[[0-9;]*m', '', line)
        padding = w - len(clean) - 2
        if padding < 0:
            padding = 0
        print(f"  {color}│ {RESET}{line}{' ' * padding}{color} │{RESET}")
    print(bottom)

def scratch_box(lines, width=None):
    """Display a Scratch-style block representation."""
    w = (width or terminal_width()) - 4
    color = BLUE
    print(f"  {color}┌{'─' * w}┐{RESET}")
    title = " 🟦  SCRATCH"
    pad = w - len(title) - 1
    print(f"  {color}│{BOLD}{WHITE}{title}{RESET}{color}{' ' * pad}│{RESET}")
    print(f"  {color}├{'─' * w}┤{RESET}")
    print(f"  {color}│{' ' * w}│{RESET}")
    for line in lines:
        import re
        clean = re.sub(r'\033\[[0-9;]*m', '', line)
        pad = w - len(clean) - 4
        if pad < 0:
            pad = 0
        print(f"  {color}│{RESET}    {line}{' ' * pad}{color}│{RESET}")
    print(f"  {color}│{' ' * w}│{RESET}")
    print(f"  {color}└{'─' * w}┘{RESET}")

def python_box(lines, width=None):
    """Display a Python code block."""
    w = (width or terminal_width()) - 4
    color = GREEN
    print(f"  {color}┌{'─' * w}┐{RESET}")
    title = " 🐍  PYTHON"
    pad = w - len(title) - 1
    print(f"  {color}│{BOLD}{WHITE}{title}{RESET}{color}{' ' * pad}│{RESET}")
    print(f"  {color}├{'─' * w}┤{RESET}")
    print(f"  {color}│{' ' * w}│{RESET}")
    for line in lines:
        import re
        clean = re.sub(r'\033\[[0-9;]*m', '', line)
        pad = w - len(clean) - 4
        if pad < 0:
            pad = 0
        print(f"  {color}│{RESET}    {CYAN}{line}{RESET}{' ' * pad}{color}│{RESET}")
    print(f"  {color}│{' ' * w}│{RESET}")
    print(f"  {color}└{'─' * w}┘{RESET}")

def comparison(scratch_lines, python_lines):
    """Show a Scratch vs Python comparison."""
    print()
    scratch_box(scratch_lines)
    print(f"  {DIM}       ↓  same idea, different notation{RESET}")
    python_box(python_lines)
    print()

def show_code(code, label="Example"):
    """Show a standalone code block."""
    print(f"\n  {DIM}{label}:{RESET}")
    python_box(code.strip().split("\n"))
    print()

def show_output(text):
    """Show what code outputs."""
    lines = text.strip().split("\n")
    w = terminal_width() - 4
    color = MAGENTA
    print(f"  {color}┌{'─' * w}┐{RESET}")
    title = " 📺  OUTPUT"
    pad = w - len(title) - 1
    print(f"  {color}│{BOLD}{WHITE}{title}{RESET}{color}{' ' * pad}│{RESET}")
    print(f"  {color}├{'─' * w}┤{RESET}")
    for line in lines:
        import re
        clean = re.sub(r'\033\[[0-9;]*m', '', line)
        pad = w - len(clean) - 4
        if pad < 0:
            pad = 0
        print(f"  {color}│{RESET}    {WHITE}{line}{RESET}{' ' * pad}{color}│{RESET}")
    print(f"  {color}└{'─' * w}┘{RESET}")
    print()

def get_code_input(starter=""):
    """Collect multiline code from the user. Returns code string or a command."""
    print(f"  {DIM}Type your code below. When finished, type {RESET}{BOLD}run{RESET}{DIM} on its own line.{RESET}")
    print(f"  {DIM}Commands: {RESET}{YELLOW}hint{RESET}{DIM}, {RESET}{YELLOW}skip{RESET}{DIM}, {RESET}{YELLOW}quit{RESET}\n")

    lines = []
    if starter:
        print(f"  {DIM}Starter code (you can copy and build on this):{RESET}")
        python_box(starter.strip().split("\n"))
        print()

    while True:
        try:
            prompt_sym = "  >>> " if not lines else "  ... "
            line = input(f"{CYAN}{prompt_sym}{RESET}")
        except (EOFError, KeyboardInterrupt):
            print()
            return "quit"

        cmd = line.strip().lower()
        if cmd == "run":
            if not lines:
                print(f"  {DIM}(No code entered yet — write some code first!){RESET}")
                continue
            return "\n".join(lines)
        elif cmd == "hint":
            return "hint"
        elif cmd == "skip":
            return "skip"
        elif cmd == "quit":
            return "quit"
        else:
            lines.append(line)

def press_enter(msg="Press Enter to continue..."):
    try:
        input(f"\n  {DIM}{msg}{RESET}")
    except (EOFError, KeyboardInterrupt):
        pass
    print()
