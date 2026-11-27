"""
Terminal formatting, ANSI color helpers, and banner displays.
Zero external dependencies.
"""

import sys

# ANSI Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"


def print_banner():
    banner = f"""{CYAN}{BOLD}
╔══════════════════════════════════════════════════════════════════════╗
║                    BRAND NEXUS A2A ORCHESTRATOR                      ║
║     Heterogeneous Multi-Agent Communication & Campaign Engine        ║
╚══════════════════════════════════════════════════════════════════════╝{RESET}
{DIM}  Autonomous Hierarchical Brand Management | Developed for Tuan Yudi{RESET}
"""
    print(banner)


def colorize(text: str, color_code: str) -> str:
    """Safely colors text if running in a TTY."""
    if sys.stdout.isatty():
        return f"{color_code}{text}{RESET}"
    return text


def print_step(agent_name: str, action: str):
    print(f"\n{YELLOW}[A2A-BUS]{RESET} {BOLD}@{agent_name.upper()}{RESET} -> {action}")


def print_agent_box(sender: str, recipient: str, intent: str, content: str):
    header = f"┌─── [{sender.upper()} -> @{recipient.upper()}] :: INTENT={intent} "
    header += "─" * max(2, 68 - len(header)) + "┐"
    footer = "└" + "─" * 68 + "┘"

    print(f"\n{CYAN}{header}{RESET}")
    for line in content.splitlines():
        print(f"│ {line}")
    print(f"{CYAN}{footer}{RESET}")
