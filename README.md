# CPU Pipeline Execution Visualizer — Professional Edition

**Interactive CPU Pipeline Simulator and Microarchitectural Performance Analyzer** — a modern, high-performance Computer Organization and Architecture (COA) educational and engineering platform. 

Simulates a classic **5-stage MIPS pipeline** (**IF · ID · EX · MEM · WB**) step by step, instruments data forwarding bypass latches, models load-use and branch hazards, audits slot conservation without double counting, and provides autonomous verification bots and topological instruction scheduling.

---

## 🎯 Primary Workflow

```
CHOOSE EXAMPLE OR ENTER CODE  ➔  CONFIGURE ARCHITECTURE  ➔  RUN SIMULATION  ➔  ANALYZE TELEMETRY
```

1. **Assembly Simulator**: Choose from textbook presets or upload custom assembly files (`.s`, `.asm`, `.txt`).
2. **Configure Pipeline**: Toggle Hardware Data Forwarding, Split-Phase Register Timing, and Branch Resolution Policy.
3. **Run Simulation**: Instant execution compiles assembly, detects dependencies, and simulates dual configurations (Forwarding ON/OFF).
4. **Explore Workspaces**: Navigate between 11 dedicated functional workspaces via the sidebar.

---

## 🏛️ The 11 Dedicated Workspaces

1. 📊 **Overview Dashboard**: High-level execution telemetry, CPI/IPC, dynamic hazard counters, stall cycles, avoided stalls, and testing status.
2. 💻 **Assembly Simulator**: Readable assembly editor, line numbers, error diagnostics, presets, register/memory initializers, and compilation controls.
3. ⏱️ **Pipeline Visualization**: Cycle-by-cycle stage cards (`IF`, `ID`, `EX`, `MEM`, `WB`), pedagogical explainer, and interactive Plotly timing diagram.
4. ⚡ **Forwarding Comparison**: Side-by-side Forwarding ON vs. OFF comparison with independent Diagram View Modes (`Window around cycle (Fast)` vs. `Full program`) and cycle synchronization.
5. ⚠️ **Hazard & Stall Analytics**: Detailed static vs. dynamic RAW counters, load-use events, stall events vs. stall clock cycles, stalls avoided, and complete searchable Event History.
6. 🧮 **Registers & Memory**: Live cycle-by-cycle inspection of registers (`R0`–`R31`) and data RAM with formal unpipelined Reference CPU differential check.
7. 📈 **Performance Analysis**: Quantitative metrics (CPI, IPC, Speedup vs. Unpipelined, Pipeline Efficiency) and hardware stage utilization bar charts.
8. 👥 **Developer Team & Progress**: 5-role architecture ownership tracking with verified pytest test suites and task completion criteria.
9. 🤖 **Intelligent Testing Bots**: Suite of 5 autonomous engineering bots for regression testing, differential invariants, DAG scheduling, stress profiling, and hazard audits.
10. 📚 **COA Learning Center**: Comprehensive educational guide, quantitative COA equations, and microarchitectural glossary.
11. ⚙️ **Settings & Configuration**: Safety bounds, execution limits, session cache clearing, and environment diagnostics.

---

## 🤖 The 5 Intelligent Engineering Bots

| Bot | Name | Purpose | Verified Checks |
|:---:|:---|:---|:---:|
| **1** | **Testing Bot** (`bots/test_bot.py`) | Textbook hand-verified regression scenarios and parser syntax edge cases. | **27 / 27 Passed** |
| **2** | **Verification Bot** (`bots/verifier_bot.py`) | Differential fuzzing against unpipelined Reference CPU across 800 pipeline runs and structural invariants. | **10 / 10 Passed** |
| **3** | **Full Stack Dev Bot** (`bots/dev_bot.py`) | DAG topological instruction scheduler, RAW/WAR/WAW ordering preservation, and assembly workload synthesis. | **17 / 17 Passed** |
| **4** | **Stress Testing Bot** (`bots/stress_bot.py`) | Scalability benchmarking across 100 to 2,000 instructions, memory allocation tracking, and safety bound truncation. | **10 / 10 Passed** |
| **5** | **Hazard Analysis Bot** (`bots/hazard_bot.py`) | Microarchitectural conservation law verification ($TotalSlots = 5 \times Cycles = Useful + Bubbles$) and zero double-counting audits. | **64 / 64 Passed** |
| **Total** | **Intelligent Multi-Bot Suite** | Complete automated engineering validation platform. | **128 / 128 Passed** |

---

## 👥 Developer Team Architecture & Module Ownership

| Role | Lead | Assigned Module | Verified Test Suite |
|:---|:---|:---|:---|
| **Instruction Parser Developer** | Alex Rivers (`AR`) | `simulator/parser.py` | `tests/test_parser.py` (13 tests) |
| **Pipeline Simulation Developer** | Marcus Vance (`MV`) | `simulator/pipeline.py`, `simulator/models.py` | `tests/test_pipeline.py`, `tests/test_reference.py` (17 tests) |
| **Hazard Detection Developer** | Sophia Chen (`SC`) | `simulator/hazards.py`, `simulator/analytics/` | `tests/test_hazards.py`, `tests/test_analytics.py` (12 tests) |
| **Forwarding & Control Hazard Developer** | David Kim (`DK`) | `simulator/forwarding.py`, control flow | `tests/test_forwarding.py` (6 tests) |
| **UI & Visualization Developer** | Elena Rostova (`ER`) | `app.py`, `ui/` | `tests/test_engine_and_explainer.py` (14 tests) |

---

## 🚀 Setup & Execution (Windows)

1. Open **PowerShell** or **Command Prompt** in the project directory:
   ```powershell
   cd pipeline-execution-visualizer
   ```

2. Run the application:
   ```powershell
   py -3.12 -m streamlit run app.py
   ```
   Or double-click `run_windows.bat`.

3. Access the web application at **`http://localhost:8501`**.

---

## 🧪 Automated Testing & Benchmarks

Run the complete pytest regression suite:
```powershell
py -3.12 -m pytest -v             # 149 unit & regression tests (100% pass)
```

Run all 5 autonomous verification bots:
```powershell
py -3.12 -m bots                  # Runs all 5 bots (128 checks, 100% pass)
```

Run the performance benchmark:
```powershell
py -3.12 -m tests.benchmark       # Measures parsing, simulation, and cycle stepping
```

---

## 📖 Supported Instruction Set Architecture (ISA)

- **R-type**: `ADD`, `SUB`, `AND`, `OR`, `XOR`, `SLT` (`rd, rs, rt`)
- **I-type**: `ADDI`, `ANDI`, `ORI`, `XORI`, `SLTI` (`rt, rs, immediate`)
- **Memory**: `LW`, `SW` (`rt, offset(rs)`)
- **Control Flow**: `BEQ`, `BNE` (`rs, rt, label`), `J` (`label`)
- **Control**: `NOP`
