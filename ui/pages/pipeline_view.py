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

    # Cycle Navigation Controls
    total_cycles = primary.total_cycles
    current_cycle = int(st.session_state.get("cycle_view", 1))
    current_cycle = max(1, min(current_cycle, total_cycles))

    c_prev, c_slider, c_next, c_reset = st.columns([1, 4, 1, 1])
    with c_prev:
        if st.button("◀ Prev Cycle", disabled=(current_cycle <= 1), use_container_width=True):
            current_cycle = max(1, current_cycle - 1)
            st.session_state["cycle_view"] = current_cycle
            st.rerun()
    with c_slider:
        selected_cycle = st.slider(
            "Clock Cycle",
            min_value=1,
            max_value=total_cycles,
            value=current_cycle,
            key="slider_cycle",
            label_visibility="collapsed",
        )
        if selected_cycle != current_cycle:
            st.session_state["cycle_view"] = selected_cycle
            current_cycle = selected_cycle
            st.rerun()
    with c_next:
        if st.button("Next Cycle ▶", disabled=(current_cycle >= total_cycles), use_container_width=True):
            current_cycle = min(total_cycles, current_cycle + 1)
            st.session_state["cycle_view"] = current_cycle
            st.rerun()
    with c_reset:
        if st.button("Reset (C1)", use_container_width=True):
            st.session_state["cycle_view"] = 1
            st.rerun()

    st.markdown(
        f"<div style='text-align:center; font-weight:700; color:#818CF8; margin-bottom:0.75rem;'>"
        f"Inspecting Clock Cycle: {current_cycle} / {total_cycles}"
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
            border_color = "#D64545" if is_bubble and "stall" in text.lower() else ("#6366F1" if not is_bubble else "#475569")
            st.markdown(
                f"""
                <div class="stage-slot" style="border-top-color: {border_color};">
                    <div class="stage-slot-name">{stage} · {fullName}</div>
                    <div class="stage-slot-content">{html.escape(text)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Pedagogical Explainer
    exp = explain_cycle(snapshot, primary.config, primary)
    with st.expander(f"🔍 Pedagogical Analysis for Cycle {current_cycle}", expanded=True):
        c_exp1, c_exp2 = st.columns(2)
        with c_exp1:
            st.markdown(f"**Stage Execution Status**: {exp.stage_summary}")
            if exp.hazard_explanation:
                st.markdown(f"⚠️ **Hazard Active**: {exp.hazard_explanation}")
            else:
                st.markdown("✅ **Hazards**: No pipeline stalls active in this cycle.")
        with c_exp2:
            if exp.forwarding_explanation:
                st.markdown(f"⚡ **Hardware Bypass**: {exp.forwarding_explanation}")
            if exp.next_cycle_preview:
                st.markdown(f"🔮 **Next Cycle Preview**: {exp.next_cycle_preview}")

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
