# Developer Team Roles & Architecture Ownership

This platform is structured across five distinct engineering responsibilities, each tied to concrete codebase modules and automated verification suites:

---

### Role 1: Instruction Parser Developer
- **Lead**: Alex Rivers (`AR`)
- **Assigned Module**: `simulator/parser.py`
- **Verification Suite**: `tests/test_parser.py` (13 tests)
- **Responsibilities**:
  - Validates MIPS-style tokens and instruction opcodes.
  - Resolves branch/jump label addresses.
  - Validates signed 32-bit immediate ranges and memory offsets.
  - Produces helpful, line-numbered syntax error messages.

---

### Role 2: Pipeline Simulation Developer
- **Lead**: Marcus Vance (`MV`)
- **Assigned Modules**: `simulator/pipeline.py`, `simulator/models.py`
- **Verification Suite**: `tests/test_pipeline.py`, `tests/test_reference.py` (17 tests)
- **Responsibilities**:
  - Implements the cycle-by-cycle synchronous 5-stage pipeline engine ($IF \to ID \to EX \to MEM \to WB$).
  - Models split-phase register file timing (first-half write, second-half read).
  - Maintains execution snapshot history.
  - Verifies architectural parity against the unpipelined reference CPU.

---

### Role 3: Hazard Detection Developer
- **Lead**: Sophia Chen (`SC`)
- **Assigned Modules**: `simulator/hazards.py`, `simulator/analytics/`
- **Verification Suite**: `tests/test_hazards.py`, `tests/test_analytics.py`, `bots/hazard_bot.py` (76 checks)
- **Responsibilities**:
  - Detects dynamic RAW dependencies in the `ID` stage.
  - Detects Load-Use hazards and commands stall bubbles.
  - Enforces zero double-counting accounting and slot conservation.

---

### Role 4: Forwarding & Control Hazard Developer
- **Lead**: David Kim (`DK`)
- **Assigned Modules**: `simulator/forwarding.py`, control-flow branches/jumps
- **Verification Suite**: `tests/test_forwarding.py` (6 tests)
- **Responsibilities**:
  - Models hardware bypass paths from `EX/MEM` and `MEM/WB` latches into `EX`.
  - Implements branch prediction policies (`predict_not_taken`, `stall`).
  - Manages speculative instruction squashing on taken branches and jumps.

---

### Role 5: UI & Visualization Developer
- **Lead**: Elena Rostova (`ER`)
- **Assigned Modules**: `app.py`, `ui/`
- **Verification Suite**: `tests/test_engine_and_explainer.py` (14 tests)
- **Responsibilities**:
  - Implements the 11-workspace modern engineering dashboard.
  - Provides responsive cycle navigation decoupled from simulation runs.
  - Renders Plotly timing diagrams with windowed fast mode.
  - Integrates the Intelligent Multi-Bot Engineering Suite.
