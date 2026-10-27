"""Teammate Bots for CPU Pipeline Visualizer.

Teammate 1 - Testing Bot:
    - TestBot       : Scenario regression testing against textbook hand-verified programs.
    - VerifierBot   : Differential testing against reference CPU across 8 configurations
                      and structural invariant verification.

Teammate 2 - Full Stack Dev Bot:
    - DevBot        : Automated hazard analysis, bottleneck detection, instruction scheduling
                      & pipeline optimization (delay slot filling), and workload synthesis.

Run both teammate bots from the terminal:   python -m bots
"""

from __future__ import annotations

from bots.dev_bot import (
    DevBot,
    analyze_code,
    optimize_schedule,
    run_dev_bot,
    synthesize_program,
)
from bots.report import BotReport, CheckResult
from bots.test_bot import run_test_bot
from bots.verifier_bot import run_verifier_bot, verify_program

__all__ = [
    "BotReport",
    "CheckResult",
    "DevBot",
    "analyze_code",
    "optimize_schedule",
    "run_dev_bot",
    "run_test_bot",
    "run_verifier_bot",
    "synthesize_program",
    "verify_program",
]
