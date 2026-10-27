# CPU Pipeline Execution Visualizer

**Interactive CPU Pipeline Simulator and Performance Analyzer** — an industry-quality Computer Organization and Architecture (COA) educational web application. Students type or upload assembly instructions, run them through a classic **5-stage pipeline** (**IF · ID · EX · MEM · WB**) step by step, observe data forwarding, hazards, stalls, and pipeline flushes, and compare execution performance.

---

## 🎯 Primary Workflow

1. **Choose an Example or Enter Code**: Select from textbook presets or upload your own `.s` / `.asm` file.
2. **Configure Pipeline Options**: Toggle data forwarding, branch resolution policy, register file half-cycle timing, and cycle limits.
3. **Run Simulation**: One-click execution compiles assembly, detects hazards, and simulates in dual configurations.
4. **Explore Results**: Seamlessly inspect cycle stages, timing diagrams, hazard events, performance metrics, and registers.

---

## ✨ Features & Architecture

### 1. Educational 5-Stage Pipeline Engine
- **IF (Instruction Fetch)**: Fetches instruction at PC and advances counter.
- **ID (Instruction Decode)**: Decodes opcode, reads source registers, and checks for hazards.
- **EX (Execute)**: Computes ALU operations, memory effective addresses, and branch evaluations with active data forwarding.
- **MEM (Memory Access)**: Executes `LW` / `SW` operations against simulated data memory.
- **WB (Write Back)**: Writes computed results back to destination registers (`R1`–`R31`).

### 2. High-Performance & Large Program Support
- **Fast Execution**: Simulates 1,000 instructions in under 16 ms.
- **Instant Stepping**: Caches simulation results so cycle navigation (Start, Prev, Next, End, Slider) takes **0.015 ms** per step without re-simulating.
- **Windowed Timing Diagram**: Handles large programs (> 500 cycles) without browser freeze using adaptive windowing centered on the active cycle.
- **Input Safeguards**: Configurable instruction limit (up to 2,000+ instructions) and 500 KB input safeguard to prevent memory exhaustion.

### 3. Seven Logical Sections
1. 🚀 **Simulator**: Assembly editor, example presets, `.s` file uploader, initial registers/memory, pipeline switches, and **Run Simulation** button.
2. 🎞️ **Pipeline View**: Step-by-step cycle controller, educational stage cards with plain-language explanations, and interactive Plotly timing diagram.
3. ⚠️ **Hazards & Forwarding**: Static RAW hazard detection, dynamic event table (stalls, forwarding, flushes), and hazard guides.
4. 📊 **Performance**: Key metric scorecards (CPI, IPC, total cycles, speedup vs non-pipelined, efficiency), and Plotly utilization bar charts.
5. 🧮 **Registers & Memory**: Cycle-by-cycle register view (`R0`–`R31`), data memory table, and formal Reference CPU correctness check.
6. ⚖️ **Compare Modes**: Side-by-side Forwarding ON vs OFF timing diagrams and cycle savings.
7. 🤖 **Testing & Learning**: Interactive Teammate Bots panel and comprehensive COA architecture guide.

---

## 👥 Dual-Bot Teammate Architecture

| Teammate Bot | Role & Implementation | Key Capabilities |
| :--- | :--- | :--- |
| **🧪 Teammate 1: Testing Bot** | QA & Differential Testing (`bots/test_bot.py`, `bots/verifier_bot.py`) | 27 textbook regression scenarios, 10 syntax checks, differential testing across 8 pipeline configurations against a non-pipelined Reference CPU. |
| **💻 Teammate 2: Full Stack Dev Bot** | Full Stack Engine & Optimizer (`bots/dev_bot.py`) | Static/dynamic hazard analyzer, DAG topological instruction scheduler (eliminates load-use stalls), workload program synthesizer (`fibonacci`, `array_sum`, `hazard_stress`, `independent_burst`). |
| **🤝 Teammate Collaboration Hub** | Interactive Pipeline (`ui/bots_panel.py`) | One-click workflow: Dev Bot optimizes code schedule and Testing Bot formally verifies 100% semantic equivalence on Reference CPU. |

---

## 🛠️ Technology Stack

- **Frontend**: Streamlit, Plotly Graph Objects, HTML5/CSS3 responsive layouts
- **Engine**: Pure Python 3.12 (no external database or heavy services required)
- **Data & Verification**: Pandas, Pytest, Differential Fuzzing Invariants

---

## 🚀 Setup & Execution (Windows)

Open **PowerShell** or **Command Prompt** in the project folder:

```powershell
cd pipeline-execution-visualizer
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Or double-click `run_windows.bat`.

The application opens automatically at **`http://localhost:8501`**.

---

## 🧪 Testing, Quality Assurance & Benchmarks

Run the complete test suite:
```powershell
py -3.12 -m pytest              # 135 unit & regression tests (100% pass)
```

Run all teammate bots:
```powershell
py -3.12 -m bots                # Runs Test Bot, Verifier Bot, and Full Stack Dev Bot (54/54 pass)
```

Run the performance benchmark:
```powershell
py -3.12 -m tests.benchmark     # Benchmarks parsing, simulation, and navigation across 10-1000 instrs
```

---

## 📖 Supported Instructions

- **R-type**: `ADD`, `SUB`, `AND`, `OR`, `XOR`, `SLT` (`rd, rs, rt`)
- **I-type**: `ADDI`, `ANDI`, `ORI`, `XORI`, `SLTI` (`rt, rs, immediate`)
- **Memory**: `LW`, `SW` (`rt, offset(rs)`)
- **Control**: `BEQ`, `BNE` (`rs, rt, label`), `J` (`label`)
- **Other**: `NOP`
- **Registers**: `R0`–`R31` (`R0` is hardwired to 0). Comments with `#`, `;`, or `//`.
