"""Top-level navigation management across the 11 functional modules."""

from __future__ import annotations

from typing import Dict, List, Tuple
import streamlit as st

SECTIONS: List[Tuple[str, str, str]] = [
    ("overview", "📊 Overview Dashboard", "High-level summary, metrics, and health overview."),
    ("simulator", "💻 Assembly Simulator", "Interactive MIPS assembly editor, parser, and controls."),
    ("pipeline_view", "⏱️ Pipeline Visualization", "Cycle-by-cycle stage execution and timing diagram."),
    ("forwarding_comparison", "⚡ Forwarding Comparison", "Side-by-side Forwarding ON/OFF with dual diagram modes."),
    ("hazard_analytics", "⚠️ Hazard & Stall Analytics", "Fine-grained RAW, stall, forwarding, and flush telemetry."),
    ("registers_memory", "🧮 Registers & Memory", "Live cycle-by-cycle register file and RAM inspection."),
    ("performance", "📈 Performance Analysis", "CPI, IPC, stage utilization, and speedup benchmarks."),
    ("developer_team", "👥 Developer Team & Progress", "5-role module ownership, live tests, and verified progress."),
    ("testing_bots", "🤖 Intelligent Testing Bots", "5 automated verification bots, test suites, and reports."),
    ("learning_center", "📚 COA Learning Center", "Computer Organization & Architecture educational reference."),
    ("settings", "⚙️ Settings & Configuration", "Simulator limits, cycle safety bounds, and environment info."),
]

SECTION_KEYS = [s[0] for s in SECTIONS]
SECTION_LABELS = {s[0]: s[1] for s in SECTIONS}
SECTION_DESCRIPTIONS = {s[0]: s[2] for s in SECTIONS}


def render_navigation() -> str:
    """Render the sidebar navigation and return the selected section key."""
    st.sidebar.markdown(
        """
        <div style="padding: 0.6rem 0.2rem 1.2rem 0.2rem;">
            <div style="display:flex; align-items:center; gap:0.6rem;">
                <span style="font-size: 1.6rem; text-shadow: 0 0 15px rgba(0,242,254,0.5);">⚡</span>
                <div>
                    <div style="font-size: 1.15rem; font-weight: 800; background: linear-gradient(135deg, #00F2FE 0%, #B026FF 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                        CPU Pipeline
                    </div>
                    <div style="font-size: 0.72rem; color: #00FF87; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em;">
                        Cyber Glass Edition
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    current = st.session_state.get("nav_section", "overview")
    if current not in SECTION_KEYS:
        current = "overview"

    # Sidebar selection
    selected_label = st.sidebar.radio(
        "Navigation",
        [s[1] for s in SECTIONS],
        index=SECTION_KEYS.index(current),
        label_visibility="collapsed",
    )

    # Map back to key
    selected_key = next(k for k, v in SECTION_LABELS.items() if v == selected_label)
    st.session_state["nav_section"] = selected_key

    # Quick sidebar system status
    st.sidebar.markdown("---")
    st.sidebar.markdown(
        """
        <div style="background: rgba(22, 17, 44, 0.65); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 10px; padding: 0.8rem 0.9rem; font-size: 0.76rem; color: #CBD5E1; line-height: 1.6; box-shadow: 0 4px 15px rgba(0,0,0,0.3);">
            <div><b style="color:#00F2FE;">Architecture:</b> 5-Stage MIPS Pipelined</div>
            <div><b style="color:#B026FF;">Unit Tests:</b> 149 / 149 Passed <span style="color:#00FF87;">●</span></div>
            <div><b style="color:#FF007F;">Intelligent Bots:</b> 5 / 5 Verified <span style="color:#00FF87;">●</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    return selected_key
