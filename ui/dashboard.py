"""Streamlit dashboard layout for CPU Pipeline Execution Visualizer.

Clean, high-performance, and educational UI architecture.
Separates simulation execution from cycle navigation, supporting large programs,
instant stepping, rich explanations, and multi-mode comparison.
"""

from __future__ import annotations

import html
from typing import Dict, List, Optional

import streamlit as st

from simulator.engine import EngineResult, run_pipeline_engine
from simulator.explainer import explain_cycle
from simulator.models import (
    BRANCH_POLICY_LABELS,
    STAGE_INFO,
    STAGES,
    PipelineConfig,
    SimulationResult,
)
from simulator.samples import DEFAULT_SAMPLE, SAMPLES
from ui import charts, guide, tables
from ui.bots_panel import render_bots_panel
from ui.helpers import show_chart, show_df
from ui.styles import inject_styles


# =========================================================================== Session State
def _init_state() -> None:
    sample = SAMPLES[DEFAULT_SAMPLE]
    st.session_state.setdefault("sample_choice", DEFAULT_SAMPLE)
    st.session_state.setdefault("code_input", sample.code)
    st.session_state.setdefault("init_regs", sample.registers)
    st.session_state.setdefault("init_mem", sample.memory)
    st.session_state.setdefault("engine_result", None)
    st.session_state.setdefault("cycle_view", 1)
    st.session_state.setdefault("window_mode", "auto")
    st.session_state.setdefault("window_size", 30)

    # Initial auto-run on first load if not simulated yet
    if st.session_state.get("engine_result") is None:
        _execute_simulation()


def _on_sample_change() -> None:
    choice = st.session_state.get("sample_choice", DEFAULT_SAMPLE)
    if choice in SAMPLES:
        sample = SAMPLES[choice]
        st.session_state["code_input"] = sample.code
        st.session_state["init_regs"] = sample.registers
        st.session_state["init_mem"] = sample.memory
        _execute_simulation()


def _on_file_upload() -> None:
    uploaded = st.session_state.get("file_uploader")
    if uploaded is not None:
        try:
            content = uploaded.getvalue().decode("utf-8")
            st.session_state["code_input"] = content
            _execute_simulation()
        except Exception as e:
            st.error(f"Failed to read uploaded file: {e}")


def _execute_simulation() -> None:
    """Executes the pipeline simulation engine once and stores the cached result."""
    code = st.session_state.get("code_input", "")
    regs = st.session_state.get("init_regs", "")
    mem = st.session_state.get("init_mem", "")

    config = PipelineConfig(
        forwarding=bool(st.session_state.get("opt_forwarding", True)),
        reg_write_first_half=bool(st.session_state.get("opt_first_half", True)),
        branch_policy=st.session_state.get("opt_policy", "predict_not_taken"),
        max_cycles=int(st.session_state.get("opt_max_cycles", 500)),
    )
    max_instr = int(st.session_state.get("opt_max_instructions", 2000))

    result = run_pipeline_engine(
        code=code,
        init_regs_str=regs,
        init_mem_str=mem,
        config=config,
        max_instructions=max_instr,
    )
    st.session_state["engine_result"] = result

    # Set cycle view to 1 or max
    if result.ok and result.primary and result.primary.total_cycles > 0:
        st.session_state["cycle_view"] = 1


# =========================================================================== Visual Components
def _render_header() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>🧠 CPU Pipeline Execution Visualizer</h1>
            <p>Interactive 5-Stage CPU Pipeline Simulator & Performance Analyzer (IF · ID · EX · MEM · WB).
            Observe data forwarding, hazard stalls, branch penalties, and performance metrics in real time.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _card(stage: str, title: str, body: str, desc: str = "", css_class: str = "") -> str:
    color = charts.STAGE_COLORS.get(stage, "#4F8EF7")
    desc_html = f'<div class="stage-desc">{html.escape(desc)}</div>' if desc else ""
    return (
        f'<div class="stage-card {css_class}" style="--accent:{color}">'
        f'<span class="stage-badge">{stage}</span>'
        f'<div class="stage-title">{html.escape(title)}</div>'
        f'<div class="stage-body">{html.escape(body)}</div>'
        f"{desc_html}</div>"
    )


# =========================================================================== Cycle Navigation Controls
def _render_cycle_controls(total_cycles: int) -> int:
    """Step controls that only modify cycle_view in session state without re-running simulation."""
    if total_cycles <= 0:
        st.caption("No cycles executed.")
        return 1

    current = int(st.session_state.get("cycle_view", 1))
    current = max(1, min(current, total_cycles))
    st.session_state["cycle_view"] = current

    def go_to(target: int) -> None:
        st.session_state["cycle_view"] = max(1, min(target, total_cycles))

    def step(delta: int) -> None:
        go_to(int(st.session_state["cycle_view"]) + delta)

    c1, c2, c3, c4, c5 = st.columns([1, 1, 1, 1, 1])
    c1.button("⏮ Start", on_click=go_to, args=(1,), key="btn_start", help="Jump to Cycle 1")
    c2.button("◀ Prev", on_click=step, args=(-1,), key="btn_prev", help="Step back 1 cycle")
    c3.button("Next ▶", on_click=step, args=(1,), key="btn_next", help="Step forward 1 cycle")
    c4.button("End ⏭", on_click=go_to, args=(total_cycles,), key="btn_end", help="Jump to final cycle")
    c5.button("🔄 Reset", on_click=go_to, args=(1,), key="btn_reset", help="Reset view to start")

    if total_cycles > 1:
        st.slider("Clock cycle", 1, total_cycles, key="cycle_view")
    else:
        st.caption("Simulation executed in 1 cycle.")

    return int(st.session_state["cycle_view"])


# =========================================================================== Section 1: Simulator & Code Input
def _render_simulator_tab(engine: Optional[EngineResult]) -> None:
    st.subheader("1 · Assembly Code & Workload")

    col_sample, col_upload = st.columns([2, 1])
    with col_sample:
        st.selectbox(
            "Load Example Program",
            list(SAMPLES),
            key="sample_choice",
            on_change=_on_sample_change,
            help="Select an educational textbook program.",
        )
        if st.session_state["sample_choice"] in SAMPLES:
            st.caption(f"ℹ️ {SAMPLES[st.session_state['sample_choice']].description}")

    with col_upload:
        st.file_uploader(
            "Upload Assembly File (.s, .asm, .txt)",
            type=["s", "asm", "txt"],
            key="file_uploader",
            on_change=_on_file_upload,
            help="Upload an assembly source file.",
        )

    st.text_area(
        "Assembly Instructions (MIPS-style, one instruction per line)",
        key="code_input",
        height=180,
        help="Supported: ADD SUB AND OR XOR SLT, ADDI ANDI ORI XORI SLTI, LW SW, BEQ BNE, J, NOP, labels, # comments.",
    )

    col_regs, col_mem = st.columns(2)
    col_regs.text_input(
        "Initial Registers (optional)",
        key="init_regs",
        help="Example: R2=10, R3=5, R4=0x10",
        placeholder="R2=10, R3=5",
    )
    col_mem.text_input(
        "Initial Memory (optional)",
        key="init_mem",
        help="Example: 100=35, 104=42",
        placeholder="100=35, 104=42",
    )

    with st.expander("⚙️ Pipeline Configuration", expanded=False):
        c1, c2 = st.columns(2)
        c1.toggle(
            "Enable Data Forwarding",
            value=True,
            key="opt_forwarding",
            help="Forward results directly from EX/MEM or MEM/WB to EX, eliminating most RAW stalls.",
        )
        c2.toggle(
            "Register File: Write in 1st half, Read in 2nd half",
            value=True,
            key="opt_first_half",
            help="Classic MIPS timing: ID can read in cycle N what WB writes in cycle N.",
        )
        c3, c4 = st.columns(2)
        labels = list(BRANCH_POLICY_LABELS.values())
        chosen = c3.selectbox(
            "Branch Resolution Policy",
            labels,
            index=0,
            key="opt_policy_label",
            help="How the pipeline handles control hazards on conditional branches.",
        )
        policy_key = next(k for k, v in BRANCH_POLICY_LABELS.items() if v == chosen)
        st.session_state["opt_policy"] = policy_key

        c4.number_input(
            "Maximum Simulation Cycles",
            min_value=20,
            max_value=5000,
            value=500,
            step=50,
            key="opt_max_cycles",
            help="Safety threshold stopping infinite loops.",
        )

    st.button("🚀 Run Simulation", type="primary", on_click=_execute_simulation, use_container_width=True)

    # Status feedback
    if engine is None:
        st.info("Click **Run Simulation** above to execute the pipeline.")
    elif not engine.ok:
        st.error("### ⚠️ Compilation & Input Errors:")
        for err in engine.errors:
            st.error(f"• {err}")
    else:
        st.success(
            f"✅ **Simulation compiled successfully**: {len(engine.program)} instruction(s), "
            f"{engine.primary.total_cycles} cycles executed ({engine.config.describe()})."
        )
        with st.expander("View Parsed Instructions Table"):
            show_df(tables.program_table(engine.program))


# =========================================================================== Section 2: Pipeline View
def _render_pipeline_tab(engine: EngineResult) -> None:
    if not engine.ok or not engine.primary or engine.primary.total_cycles == 0:
        st.info("Load and run a valid assembly program to view the pipeline execution.")
        return

    primary = engine.primary
    total_cycles = primary.total_cycles

    st.subheader("2 · Step-by-Step Cycle Inspection")
    view_cycle = _render_cycle_controls(total_cycles)

    # Educational explanation for current cycle
    exp = explain_cycle(primary, view_cycle)

    st.markdown(
        f"""
        <div class="cycle-box">
            <h4 style="margin: 0 0 0.35rem 0;">🕒 Cycle {view_cycle} of {total_cycles}</h4>
            <div style="font-size: 0.95rem; font-weight: 500; margin-bottom: 0.4rem;">{html.escape(exp.simple_summary)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if exp.hazard_summary:
        st.warning(exp.hazard_summary)
    if exp.forwarding_summary:
        st.success(exp.forwarding_summary)

    # Five Stage Cards
    cols = st.columns(5)
    for col, stage in zip(cols, STAGES):
        detail = exp.stages.get(stage)
        if detail:
            css = detail.status
            col.markdown(
                _card(stage, detail.stage_name, detail.instruction, detail.explanation, css),
                unsafe_allow_html=True,
            )

    if exp.state_changes:
        st.markdown("**State Modifications in this Cycle:**")
        for sc in exp.state_changes:
            st.markdown(f'<div class="note-line">{html.escape(sc)}</div>', unsafe_allow_html=True)

    if exp.next_cycle_preview:
        st.caption(f"🔮 **Preview**: {exp.next_cycle_preview}")

    st.divider()

    # Timing Diagram
    st.subheader("Interactive Pipeline Timing Diagram")
    st.markdown(charts.legend_html(), unsafe_allow_html=True)

    # Windowing controls for large programs
    is_large = total_cycles > 35 or len(primary.instructions) > 25
    col_win, col_range = st.columns([1, 2])
    with col_win:
        win_choice = st.radio(
            "Diagram View Mode",
            ["Window around cycle (Fast)", "Full program"],
            index=0 if is_large else 1,
            key="win_choice",
            horizontal=True,
        )

    cycle_window = None
    if win_choice == "Window around cycle (Fast)":
        win_size = 25
        w_start = max(1, view_cycle - 12)
        w_end = min(total_cycles, w_start + win_size)
        cycle_window = (w_start, w_end)
        with col_range:
            st.caption(f"Showing cycle window: **{w_start} to {w_end}** (centered on cycle {view_cycle})")

    fig = charts.timing_diagram(
        primary,
        title=f"Timing Diagram ({primary.config.describe()})",
        highlight_cycle=view_cycle,
        cycle_window=cycle_window,
    )
    show_chart(fig, key=f"timing_diagram_view_{win_choice}")

    with st.expander("📋 View All Cycles in One Table"):
        show_df(tables.cycle_table(primary))


# =========================================================================== Section 3: Hazards & Forwarding
def _render_hazards_tab(engine: EngineResult) -> None:
    if not engine.ok or not engine.primary:
        st.info("Load and run instructions to analyze hazards.")
        return

    primary = engine.primary

    st.subheader("Data Hazards (RAW) & Control Hazards")

    st.markdown(
        """
        - **RAW Hazard (Read After Write)**: Instruction needs a register value computed by an earlier instruction.
        - **Load-Use Hazard**: Load only provides data at the end of MEM stage, requiring 1 stall cycle even with forwarding.
        - **Control Hazard**: Taken branches or jumps redirect the program counter, causing wasted fetch slots or pipeline flushes.
        """
    )

    st.markdown("#### Static RAW Hazards in Program Code")
    if engine.raw_hazards:
        show_df(tables.raw_hazard_table(engine.raw_hazards, engine.program))
    else:
        st.success("✅ No static RAW hazards detected between consecutive instructions.")

    if engine.control_instructions:
        names = ", ".join(f"#{i.index + 1}: {i.text}" for i in engine.control_instructions)
        st.info(f"ℹ️ Control Instructions in Program: {names}")

    st.markdown("#### Dynamic Simulation Events Recorded")
    kinds = st.multiselect(
        "Filter Event Types",
        ["stall", "forward", "flush", "control_stall"],
        default=["stall", "forward", "flush", "control_stall"],
        key="event_kinds_filter",
    )
    events_df = tables.events_table(primary.events, kinds)
    if len(events_df):
        show_df(events_df)
    else:
        st.caption("No events matching the selected filter.")


# =========================================================================== Section 4: Performance
def _render_performance_tab(engine: EngineResult) -> None:
    if not engine.ok or not engine.primary:
        st.info("Run a simulation to view performance metrics.")
        return

    primary = engine.primary
    metrics = engine.metrics_primary
    m_on = engine.metrics_on
    m_off = engine.metrics_off

    st.subheader("Performance Metrics & Analyzer")

    r1 = st.columns(4)
    r1[0].metric("Total Cycles", metrics.total_cycles)
    r1[1].metric("CPI", f"{metrics.cpi:.2f}" if metrics.cpi is not None else "n/a")
    r1[2].metric("IPC", f"{metrics.ipc:.2f}" if metrics.ipc is not None else "n/a")
    r1[3].metric("Efficiency", f"{100 * metrics.efficiency:.1f}%" if metrics.efficiency is not None else "n/a")

    r2 = st.columns(4)
    r2[0].metric("Instructions Retired", metrics.instructions_retired)
    r2[1].metric("Data Stalls", f"{metrics.data_stall_cycles} cycles")
    r2[2].metric("Control Penalty", f"{metrics.control_penalty_cycles} cycles")
    r2[3].metric("Forwarding Events", metrics.forwarding_events)

    st.markdown("#### Forwarding ON vs OFF Comparison")
    comparison: Dict[str, PerformanceMetrics] = {"Forwarding ON": m_on, "Forwarding OFF": m_off}
    show_df(tables.metrics_table(comparison))

    saved = m_off.total_cycles - m_on.total_cycles
    if saved > 0 and m_off.total_cycles:
        pct = round(100 * saved / m_off.total_cycles, 1)
        st.success(f"⚡ Data Forwarding eliminates **{saved} stall cycles** ({pct}% cycle reduction) for this program!")
    else:
        st.info("ℹ️ Forwarding does not alter cycle count (no RAW hazards or straight independent code).")

    c_left, c_right = st.columns(2)
    with c_left:
        show_chart(
            charts.bar_chart(
                ["Forwarding ON", "Forwarding OFF"],
                [m_on.total_cycles, m_off.total_cycles],
                [charts.FORWARD_ON_COLOR, charts.FORWARD_OFF_COLOR],
                "Total Execution Cycles",
                "Cycles",
            ),
            key="perf_cycles_bar",
        )
    with c_right:
        show_chart(
            charts.utilization_chart(
                {"Forwarding ON": m_on.stage_utilization, "Forwarding OFF": m_off.stage_utilization},
                {"Forwarding ON": charts.FORWARD_ON_COLOR, "Forwarding OFF": charts.FORWARD_OFF_COLOR},
            ),
            key="perf_util_bar",
        )

    with st.expander("📖 Performance Formulas Explained"):
        st.markdown(
            """
            - **CPI (Cycles Per Instruction)**: `Total Cycles / Retired Instructions`. Ideal is close to 1.0.
            - **IPC (Instructions Per Cycle)**: `1 / CPI`. Throughput metric.
            - **Ideal Cycles**: `Instructions + 4` (cycles to fill pipeline and execute without any hazards).
            - **Speedup vs Non-Pipelined**: `(5 × Instructions) / Pipelined Cycles`. Shows parallel pipelined advantage.
            - **Stage Utilization**: Fraction of cycles each stage carried a useful (non-stalled, non-flushed) instruction.
            """
        )


# =========================================================================== Section 5: Registers & Memory
def _render_state_tab(engine: EngineResult) -> None:
    if not engine.ok or not engine.primary:
        st.info("Run a simulation to inspect registers and memory.")
        return

    primary = engine.primary
    if not primary.cycles:
        st.info("No cycle data recorded.")
        return

    view_cycle = int(st.session_state.get("cycle_view", 1))
    view_cycle = max(1, min(view_cycle, primary.total_cycles))
    snapshot = primary.cycles[view_cycle - 1]

    st.subheader(f"Registers & Memory (after Cycle {view_cycle})")

    col_opt, col_ref = st.columns([1, 2])
    with col_opt:
        show_all = st.checkbox("Show all 32 registers (R0–R31)", value=False, key="state_show_all")

    with col_ref:
        ref = engine.reference
        if ref and not ref.truncated and not primary.truncated:
            if primary.registers == ref.registers and primary.memory == ref.memory:
                st.success("✅ **Reference Check**: Pipelined state matches non-pipelined Reference CPU exactly.")
            else:
                st.error("❌ **Discrepancy**: Pipelined result differs from Reference CPU.")

    c_regs, c_mem = st.columns(2)
    with c_regs:
        st.markdown(f"#### 🧮 Registers (Cycle {view_cycle})")
        show_df(tables.registers_table(snapshot.registers, only_nonzero=not show_all))

    with c_mem:
        st.markdown("#### 💾 Memory State (End of Run)")
        mem_df = tables.memory_table(primary.memory)
        if len(mem_df):
            show_df(mem_df)
        else:
            st.caption("Memory is unwritten (empty).")


# =========================================================================== Section 6: Compare Modes
def _render_compare_tab(engine: EngineResult) -> None:
    if not engine.ok or not engine.primary:
        st.info("Run a simulation to compare execution modes.")
        return

    st.subheader("Side-by-Side Mode Comparison")
    st.markdown("Compare execution behavior with **Forwarding ON** vs **Forwarding OFF**.")

    cpi_on = f"{engine.metrics_on.cpi:.2f}" if engine.metrics_on.cpi is not None else "n/a"
    cpi_off = f"{engine.metrics_off.cpi:.2f}" if engine.metrics_off.cpi is not None else "n/a"

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### ⚡ Forwarding ON")
        st.caption(f"Total cycles: {engine.on.total_cycles} · CPI: {cpi_on}")
        fig_on = charts.timing_diagram(engine.on, title="Forwarding ON")
        show_chart(fig_on, key="compare_fig_on")

    with col2:
        st.markdown("### 🛑 Forwarding OFF")
        st.caption(f"Total cycles: {engine.off.total_cycles} · CPI: {cpi_off}")
        fig_off = charts.timing_diagram(engine.off, title="Forwarding OFF")
        show_chart(fig_off, key="compare_fig_off")


# =========================================================================== Section 7: Testing & Learning
def _render_learning_tab(engine: Optional[EngineResult]) -> None:
    st.subheader("Testing Bots, Dev Bot & Educational Guide")

    loaded_dict = None
    if engine and engine.ok:
        loaded_dict = {
            "code": engine.code,
            "program": engine.program,
            "regs": engine.initial_registers,
            "mem": engine.initial_memory,
        }

    tab_bots, tab_guide = st.tabs(["🤖 Teammate Bots Panel", "📚 COA Pipeline Architecture Guide"])

    with tab_bots:
        render_bots_panel(loaded_dict)

    with tab_guide:
        guide.render_guide()


# =========================================================================== Main Entry Point
def render_dashboard() -> None:
    inject_styles()
    _init_state()
    _render_header()

    engine_res: Optional[EngineResult] = st.session_state.get("engine_result")

    # 7 Clear, Organized Logical Tabs
    tab_names = [
        "🚀 Simulator",
        "🎞️ Pipeline View",
        "⚠️ Hazards & Forwarding",
        "📊 Performance",
        "🧮 Registers & Memory",
        "⚖️ Compare Modes",
        "🤖 Testing & Learning",
    ]
    tabs = st.tabs(tab_names)

    with tabs[0]:
        _render_simulator_tab(engine_res)

    with tabs[1]:
        _render_pipeline_tab(engine_res)

    with tabs[2]:
        _render_hazards_tab(engine_res)

    with tabs[3]:
        _render_performance_tab(engine_res)

    with tabs[4]:
        _render_state_tab(engine_res)

    with tabs[5]:
        _render_compare_tab(engine_res)

    with tabs[6]:
        _render_learning_tab(engine_res)
