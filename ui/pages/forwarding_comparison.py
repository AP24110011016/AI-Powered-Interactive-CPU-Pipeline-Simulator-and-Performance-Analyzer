"""Forwarding ON/OFF Comparison Workspace with independent diagram view modes."""

from __future__ import annotations

from typing import Optional, Tuple
import streamlit as st

from simulator.engine import EngineResult
from ui import charts
from ui.helpers import show_chart


def render_forwarding_comparison(engine: Optional[EngineResult]) -> None:
    """Render side-by-side Forwarding ON vs OFF comparison with independent view modes."""
    if engine is None or not engine.ok or engine.on is None or engine.off is None:
        st.info("Please run a simulation in the **Assembly Simulator** to generate comparison telemetry.")
        return

    st.markdown("## ⚡ Forwarding ON vs Forwarding OFF Comparison")
    st.caption("Measure the architectural performance impact of hardware data forwarding and bypassing.")

    res_on = engine.on
    res_off = engine.off
    met_on = engine.metrics_on
    met_off = engine.metrics_off

    # Top Comparative Metrics Bar
    saved_cycles = max(0, res_off.total_cycles - res_on.total_cycles)
    stall_reduction = max(0, met_off.data_stall_cycles - met_on.data_stall_cycles)
    speedup_pct = (
        ((res_off.total_cycles - res_on.total_cycles) / res_off.total_cycles * 100.0)
        if res_off.total_cycles > 0
        else 0.0
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Execution Cycles</div>
                <div class="metric-value" style="color:#00F2FE;">{res_on.total_cycles} <span style="font-size:0.95rem; color:#94A3B8;">vs {res_off.total_cycles}</span></div>
                <div class="metric-sub" style="color:#00FF87;">Saved: {saved_cycles} cycles ({speedup_pct:.1f}% faster)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Data Stall Cycles</div>
                <div class="metric-value" style="color:#FF1744;">{met_on.data_stall_cycles} <span style="font-size:0.95rem; color:#94A3B8;">vs {met_off.data_stall_cycles}</span></div>
                <div class="metric-sub" style="color:#00FF87;">Eliminated: {stall_reduction} stalls</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        cpi_on = f"{met_on.cpi:.2f}" if met_on.cpi is not None else "n/a"
        cpi_off = f"{met_off.cpi:.2f}" if met_off.cpi is not None else "n/a"
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">CPI Comparison</div>
                <div class="metric-value" style="color:#B026FF;">{cpi_on} <span style="font-size:0.95rem; color:#94A3B8;">vs {cpi_off}</span></div>
                <div class="metric-sub">Lower is better</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Forwarding Events</div>
                <div class="metric-value" style="color:#00FF87;">{met_on.forwarding_events} <span style="font-size:0.95rem; color:#94A3B8;">vs 0</span></div>
                <div class="metric-sub">EX/MEM + MEM/WB paths</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # Synchronization Control
    sync_cycles = st.toggle("🔗 Synchronize Cycle Navigation Between Modes", value=True, key="compare_sync_toggle")

    # Split Comparison Columns
    col_on, col_off = st.columns(2)

    # ---------------- Side A: Forwarding ON
    with col_on:
        st.markdown("### ⚡ Side A: Forwarding ON")
        st.caption(f"Hardware bypass enabled · Total Cycles: {res_on.total_cycles}")

        # Independent Diagram View Mode with exact options
        mode_on = st.radio(
            "Diagram View Mode (Forwarding ON)",
            ["Window around cycle (Fast)", "Full program"],
            index=0 if res_on.total_cycles > 25 else 1,
            key="compare_mode_on",
            horizontal=True,
        )

        # Cycle navigation
        cycle_on = st.slider(
            "Cycle (Forwarding ON)",
            min_value=1,
            max_value=res_on.total_cycles,
            value=min(int(st.session_state.get("compare_cycle_on", 1)), res_on.total_cycles),
            key="compare_cycle_on",
        )

        window_on: Optional[Tuple[int, int]] = None
        if mode_on == "Window around cycle (Fast)":
            start = max(1, cycle_on - 12)
            end = min(res_on.total_cycles, cycle_on + 12)
            window_on = (start, end)

        fig_on = charts.timing_diagram(
            res_on,
            title="Forwarding ON Execution",
            highlight_cycle=cycle_on,
            cycle_window=window_on,
        )
        show_chart(fig_on, key=f"comp_fig_on_{cycle_on}_{mode_on}")

    # ---------------- Side B: Forwarding OFF
    with col_off:
        st.markdown("### 🛑 Side B: Forwarding OFF")
        st.caption(f"Pure stall & bubble insertion · Total Cycles: {res_off.total_cycles}")

        # Independent Diagram View Mode with exact options
        mode_off = st.radio(
            "Diagram View Mode (Forwarding OFF)",
            ["Window around cycle (Fast)", "Full program"],
            index=0 if res_off.total_cycles > 25 else 1,
            key="compare_mode_off",
            horizontal=True,
        )

        # Cycle navigation (synchronized or independent)
        default_off = cycle_on if sync_cycles else int(st.session_state.get("compare_cycle_off", 1))
        cycle_off = st.slider(
            "Cycle (Forwarding OFF)",
            min_value=1,
            max_value=res_off.total_cycles,
            value=min(default_off, res_off.total_cycles),
            key="compare_cycle_off",
            disabled=sync_cycles,
        )
        if sync_cycles:
            cycle_off = min(cycle_on, res_off.total_cycles)

        window_off: Optional[Tuple[int, int]] = None
        if mode_off == "Window around cycle (Fast)":
            start = max(1, cycle_off - 12)
            end = min(res_off.total_cycles, cycle_off + 12)
            window_off = (start, end)

        fig_off = charts.timing_diagram(
            res_off,
            title="Forwarding OFF Execution",
            highlight_cycle=cycle_off,
            cycle_window=window_off,
        )
        show_chart(fig_off, key=f"comp_fig_off_{cycle_off}_{mode_off}")
