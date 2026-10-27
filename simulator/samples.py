"""Ready-made example programs shown in the UI drop-down."""

from __future__ import annotations

from typing import Dict, NamedTuple


class Sample(NamedTuple):
    description: str
    code: str
    registers: str = ""
    memory: str = ""


SAMPLES: Dict[str, Sample] = {
    "Basic RAW hazard chain (assignment sample)": Sample(
        "Each instruction needs the result of the one before it - a chain of RAW hazards.",
        "ADD R1, R2, R3\nSUB R4, R1, R5\nAND R6, R4, R7",
        "R2=10, R3=5, R5=2, R7=12",
    ),
    "Load-use hazard": Sample(
        "A load followed directly by its user: even forwarding needs one stall cycle.",
        "LW  R1, 0(R2)\nADD R3, R1, R4\nSUB R5, R3, R4",
        "R2=100, R4=7",
        "100=35",
    ),
    "No hazards (independent instructions)": Sample(
        "No instruction uses a register written by a nearby instruction: the ideal pipeline.",
        "ADD R1, R2, R3\nADD R4, R5, R6\nADD R7, R2, R5\nSUB R8, R3, R6",
        "R2=1, R3=2, R5=3, R6=4",
    ),
    "Store then load (memory)": Sample(
        "Writes a value to memory and reads it back.",
        "SW R5, 0(R2)\nLW R6, 0(R2)\nADD R7, R6, R6",
        "R2=200, R5=42",
    ),
    "Taken branch (control hazard)": Sample(
        "BEQ jumps over two instructions; wrong-path instructions are flushed.",
        "BEQ R1, R1, skip\nADD R2, R2, R2\nADD R3, R3, R3\nskip: ADD R4, R4, R4",
        "R1=5, R2=1, R3=1, R4=1",
    ),
    "Unconditional jump": Sample(
        "J skips an instruction; the pipeline loses one fetch slot.",
        "J end\nADD R1, R1, R1\nend: ADD R2, R2, R2",
        "R1=1, R2=1",
    ),
    "Countdown loop": Sample(
        "A loop that runs three times: data hazards and branch penalties together.",
        "ADDI R1, R0, 3\nloop: ADDI R1, R1, -1\nADDI R2, R2, 10\nBNE R1, R0, loop\nADD R3, R2, R2",
        "",
    ),
}

DEFAULT_SAMPLE = "Basic RAW hazard chain (assignment sample)"
