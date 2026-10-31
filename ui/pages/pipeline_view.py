"""Pipeline Visualization Workspace: stage cards, timing diagram, and pedagogical explainer."""

from __future__ import annotations

import html
from typing import Optional
import streamlit as st

from simulator.engine import EngineResult
from simulator.explainer import explain_cycle
from simulator.models import STAGE_INFO, STAGES
from ui import charts
from ui.helpers import show_chart


def render_pipeline_view(engine: Optional[EngineResult]) -> None:
    """Render the cycle-by-cycle stage cards, navigation controls, and timing diagram."""
    if engine is None or not engine.ok or engine.primary is None:
        st.info("Please run a simulation in the **Assembly Simulator** first.")
        return

    primary = engine.primary
    if primary.total_cycles == 0:
        st.warning("No execution cycles were generated.")
        return

    st.markdown("## ⏱️ Pipeline Execution Visualization")
    st.caption("Cycle-by-cycle microarchitectural stage state, hardware bypass signals, and interactive timing diagram.")

    # Dynamic per-stage luminous colors (no routine blue/white!)
    stage_colors = {
        "IF": "#00F2FE",   # Cyan
        "ID": "#B026FF",   # Ultraviolet
        "EX": "#00FF87",   # Emerald
        "MEM": "#FF9E00",  # Amber
        "WB": "#FF007F",   # Hot Magenta
    }

    # Cycle Navigation Controls
    total_cycles = primary.total_cycles
    current_cycle = int(st.session_state.get("cycle_view", 1))
    current_cycle = max(1, min(current_cycle, total_cycles))

    def _sync_slider():
        st.session_state["cycle_view"] = st.session_state.get("slider_cycle", 1)

    c_prev, c_slider, c_next, c_reset = st.columns([1, 4, 1, 1])
    with c_prev:
        if st.button("◀ Prev Cycle", disabled=(current_cycle <= 1), use_container_width=True):
            st.session_state["cycle_view"] = max(1, current_cycle - 1)
            st.rerun()
    with c_slider:
        selected_cycle = st.slider(
            "Clock Cycle",
            min_value=1,
            max_value=total_cycles,
            value=current_cycle,
            key="slider_cycle",
            on_change=_sync_slider,
            label_visibility="collapsed",
        )
        current_cycle = selected_cycle
        st.session_state["cycle_view"] = current_cycle

    with c_next:
        if st.button("Next Cycle ▶", disabled=(current_cycle >= total_cycles), use_container_width=True):
            st.session_state["cycle_view"] = min(total_cycles, current_cycle + 1)
            st.rerun()
    with c_reset:
        if st.button("Reset (C1)", use_container_width=True):
            st.session_state["cycle_view"] = 1
            st.rerun()

    st.markdown(
        f"<div style='text-align:center; font-weight:800; font-size:1.05rem; color:#00F2FE; margin-bottom:0.75rem;'>"
        f"⚡ Inspecting Clock Cycle: {current_cycle} / {total_cycles}"
        f"</div>",
        unsafe_allow_html=True,
    )

    # 5 Pipeline Stage Cards
    snapshot = primary.cycles[current_cycle - 1]
    stage_cols = st.columns(5)
    for idx, stage in enumerate(STAGES):
        text = snapshot.stages.get(stage, "—")
        fullName, purpose = STAGE_INFO.get(stage, (stage, ""))

        with stage_cols[idx]:
            is_bubble = "bubble" in text.lower() or text == "—"
            if is_bubble and "stall" in text.lower():
                border_color = "#FF1744"
                glow = "box-shadow: 0 0 15px rgba(255, 23, 68, 0.4);"
            elif is_bubble:
                border_color = "rgba(255, 255, 255, 0.2)"
                glow = ""
            else:
                border_color = stage_colors.get(stage, "#00F2FE")
                glow = f"box-shadow: 0 0 18px {border_color}33;"

            st.markdown(
                f"""
                <div class="stage-slot" style="border-top: 3.5px solid {border_color}; {glow}">
                    <div class="stage-slot-name" style="color: {border_color};">{stage} · {fullName}</div>
                    <div class="stage-slot-content">{html.escape(text)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Pedagogical Explainer
    exp = explain_cycle(primary, current_cycle)
    with st.expander(f"🔍 Pedagogical Analysis for Cycle {current_cycle}", expanded=True):
        c_exp1, c_exp2 = st.columns(2)
        with c_exp1:
            st.markdown(f"**Stage Execution Status**: {exp.simple_summary}")
            if exp.hazard_summary:
                st.markdown(f"⚠️ **Hazard Active**: {exp.hazard_summary}")
            else:
                st.markdown("✅ **Hazards**: No pipeline stalls active in this cycle.")
        with c_exp2:
            if exp.forwarding_summary:
                st.markdown(f"⚡ **Hardware Bypass**: {exp.forwarding_summary}")
            if exp.next_cycle_preview:
                st.markdown(f"🔮 **Next Cycle Preview**: {exp.next_cycle_preview}")
            if exp.state_changes:
                st.markdown(f"💾 **State Writes**: {', '.join(exp.state_changes)}")

    # Interactive Timing Diagram
    st.markdown("### 📊 Pipeline Timing Diagram")
    c_diag_opt, c_legend = st.columns([2, 1])
    with c_diag_opt:
        diag_mode = st.radio(
            "Diagram View Mode",
            ["Window around cycle (Fast)", "Full program"],
            index=0 if primary.total_cycles > 30 else 1,
            horizontal=True,
            key="pipe_diag_mode",
        )
    with c_legend:
        st.markdown(charts.legend_html(), unsafe_allow_html=True)

    window = None
    if diag_mode.startswith("Window"):
        start = max(1, current_cycle - 15)
        end = min(total_cycles, current_cycle + 15)
        window = (start, end)

    fig = charts.timing_diagram(
        primary,
        title=f"Pipeline Timing Diagram (Cycle {current_cycle})",
        highlight_cycle=current_cycle,
        cycle_window=window,
    )
    show_chart(fig, key="pipe_view_fig")
