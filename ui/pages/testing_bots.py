"""Intelligent Testing Bots Workspace: live runner for the 5 engineering bots."""

from __future__ import annotations

import json
from typing import Dict, List, Optional
import streamlit as st

from bots.bot_runner import (
    BOT_REGISTRY,
    export_reports_json,
    export_reports_markdown,
    run_all_bots,
    run_single_bot,
)
from bots.dev_bot import DevBot, analyze_code, optimize_schedule, synthesize_program
from bots.report import BotReport
from simulator.engine import EngineResult


def render_testing_bots(engine: Optional[EngineResult]) -> None:
    """Render the intelligent multi-bot testing, verification, and development workspace."""
    st.markdown("## 🤖 Intelligent Multi-Bot Engineering Suite")
    st.caption("Automated regression testing, invariant verification, instruction scheduling, stress profiling, and hazard audits.")

    tab_runner, tab_devbot = st.tabs(["🚀 Bot Test Runner & Reports", "🛠️ Full Stack Dev Bot Optimizer"])

    # ---------------- TAB 1: Bot Test Runner
    with tab_runner:
        st.markdown("### Run Automated Verification Bots")
        b_col1, b_col2, b_col3 = st.columns([2, 1, 1])
        with b_col1:
            selected_bot = st.selectbox(
                "Select Bot to Execute",
                ["all"] + list(BOT_REGISTRY.keys()),
                format_func=lambda k: "Run All 5 Bots in Sequence" if k == "all" else BOT_REGISTRY[k]["name"],
            )
        with b_col2:
            st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)
            run_btn = st.button("▶ Execute Selected Bot(s)", type="primary", use_container_width=True)

        # Execution logic
        if run_btn:
            with st.spinner("Executing verification bots..."):
                if selected_bot == "all":
                    reports = run_all_bots()
                else:
                    reports = [run_single_bot(selected_bot)]
                st.session_state["cached_bot_reports"] = reports

        reports: Optional[List[BotReport]] = st.session_state.get("cached_bot_reports")

        if reports:
            total_checks = sum(r.total for r in reports)
            passed_checks = sum(r.passed for r in reports)
            all_ok = all(r.all_passed for r in reports)

            # Header status
            if all_ok:
                st.success(f"✅ **All Bot Verifications Passed**: {passed_checks} / {total_checks} checks satisfied (100%).")
            else:
                st.error(f"❌ **Failures Detected**: {passed_checks} / {total_checks} checks passed.")

            # Individual bot report accordions
            for r in reports:
                status_icon = "✅" if r.all_passed else "❌"
                with st.expander(f"{status_icon} {r.bot} ({r.passed}/{r.total} Passed)", expanded=not r.all_passed):
                    if r.stats:
                        st.caption("Telemetry: " + " · ".join(f"**{k}**: {v}" for k, v in r.stats.items()))

                    # Display check results
                    for check in r.checks:
                        c_icon = "🟢" if check.passed else "🔴"
                        detail_str = f" — *{check.detail}*" if check.detail else ""
                        st.markdown(f"{c_icon} **{check.name}**{detail_str}")

                    if r.failures:
                        st.error("Failure logs:")
                        for f in r.failures:
                            st.code(f)

            # Export reports buttons
            st.markdown("#### 📥 Export Test Reports")
            col_exp1, col_exp2 = st.columns(2)
            with col_exp1:
                json_data = export_reports_json(reports)
                st.download_button(
                    "Download Reports (JSON)",
                    data=json_data,
                    file_name="cpu_pipeline_bot_report.json",
                    mime="application/json",
                    use_container_width=True,
                )
            with col_exp2:
                md_data = export_reports_markdown(reports)
                st.download_button(
                    "Download Reports (Markdown)",
                    data=md_data,
                    file_name="cpu_pipeline_bot_report.md",
                    mime="text/markdown",
                    use_container_width=True,
                )
        else:
            st.info("Select a bot above and click **Execute Selected Bot(s)** to run verification checks.")

    # ---------------- TAB 2: Full Stack Dev Bot Optimizer
    with tab_devbot:
        st.markdown("### 🛠️ Full Stack Dev Bot: Topological Instruction Scheduling")
        st.caption("Analyzes RAW, WAR, WAW dependencies and safely reorders instructions to eliminate load-use bubbles.")

        cur_code = engine.code if engine and engine.ok else st.session_state.get("code_input", "")

        c_opt1, c_opt2 = st.columns([1, 1])
        with c_opt1:
            st.markdown("#### 📄 Original Assembly Code")
            st.code(cur_code, language="mips")

        with c_opt2:
            st.markdown("#### ⚡ Optimization Controls")
            if st.button("🚀 Run Dev Bot DAG Optimization", use_container_width=True):
                dev = DevBot()
                opt_res = dev.optimize(cur_code)
                st.session_state["devbot_opt_result"] = opt_res

            opt_res = st.session_state.get("devbot_opt_result")
            if opt_res:
                if opt_res.success:
                    st.success(
                        f"✅ **Optimization Complete**: Eliminated {opt_res.stalls_eliminated} stall(s) "
                        f"({opt_res.cycles_before} ➔ {opt_res.cycles_after} cycles)."
                    )
                    st.code(opt_res.optimized_code, language="mips")
                    if st.button("Apply Optimized Code to Simulator", type="primary"):
                        st.session_state["code_input"] = opt_res.optimized_code
                        st.session_state["engine_result"] = None
                        st.session_state["nav_section"] = "simulator"
                        st.rerun()
                else:
                    st.warning(f"Could not optimize further: {opt_res.error_message}")
            else:
                st.info("Click **Run Dev Bot DAG Optimization** to inspect dependency graph and schedule instructions.")

        # Workload Synthesis
        st.markdown("---")
        st.markdown("#### 🧪 Workload Synthesis")
        st.caption("Generate verified synthetic assembly benchmark patterns directly from the Dev Bot.")
        syn_col1, syn_col2 = st.columns([2, 1])
        with syn_col1:
            template_name = st.selectbox(
                "Select Synthesis Template",
                ["fibonacci", "array_sum", "hazard_stress", "independent_burst"],
            )
        with syn_col2:
            st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)
            if st.button("Synthesize Program", use_container_width=True):
                dev = DevBot()
                syn_prog = dev.synthesize(template_name)
                st.session_state["code_input"] = syn_prog.code
                st.session_state["init_regs"] = syn_prog.suggested_regs
                st.session_state["init_mem"] = syn_prog.suggested_mem
                st.session_state["engine_result"] = None
                st.session_state["nav_section"] = "simulator"
                st.success(f"Synthesized '{template_name}'. Applied to simulator!")
                st.rerun()
