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
        <div style="padding: 0.5rem 0 1.0rem 0;">
            <div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF; letter-spacing: -0.01em;">
                🧠 CPU Pipeline
            </div>
            <div style="font-size: 0.78rem; color: #818CF8; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em;">
                Professional Edition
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
        <div style="font-size: 0.75rem; color: #94A3B8; line-height: 1.5;">
            <div><b>Core Engine:</b> 5-Stage MIPS</div>
            <div><b>Test Suite:</b> 149 Unit Tests <span style="color:#34D399;">●</span></div>
            <div><b>Intelligent Bots:</b> 5 Active <span style="color:#34D399;">●</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    return selected_key
