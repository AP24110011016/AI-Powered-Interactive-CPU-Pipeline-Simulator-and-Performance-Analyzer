"""Professional Theme and CSS Design System for CPU Pipeline Visualizer.

Based on modern engineering dashboard design:
- 14px base font size, 16px icon sizing
- Clean typography: Inter, system-ui, JetBrains Mono
- Crisp dark-mode palette (#0B0F19 background, #111827 surface, #1E293B border)
- High contrast, subtle borders, no distracting gradients or slow animations
"""

from __future__ import annotations

import streamlit as st

THEME_CSS = """
<style>
/* Base layout & typography */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-size: 14px;
    color: #F1F5F9;
}

code, kbd, samp, pre {
    font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace !important;
    font-size: 13px !important;
}

.block-container {
    padding-top: 1.0rem !important;
    padding-bottom: 2.5rem !important;
    max-width: 1440px !important;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #0D1322 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 13px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #94A3B8;
}

/* Professional Header Banner */
.pro-banner {
    background: #111827;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-left: 4px solid #6366F1;
    border-radius: 8px;
    padding: 1rem 1.4rem;
    margin-bottom: 1.2rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.pro-banner-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: #FFFFFF;
    margin: 0;
    letter-spacing: -0.01em;
}
.pro-banner-desc {
    font-size: 0.88rem;
    color: #94A3B8;
    margin: 0.2rem 0 0 0;
}
.pro-banner-badge {
    background: rgba(99, 102, 241, 0.15);
    color: #818CF8;
    border: 1px solid rgba(99, 102, 241, 0.3);
    padding: 0.3rem 0.7rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 600;
}

/* Metric KPI Card */
.metric-card {
    background: #111827;
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 8px;
    padding: 0.85rem 1.1rem;
    margin-bottom: 0.8rem;
    transition: border-color 0.15s ease;
}
.metric-card:hover {
    border-color: rgba(99, 102, 241, 0.4);
}
.metric-label {
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #94A3B8;
    margin-bottom: 0.25rem;
}
.metric-value {
    font-size: 1.55rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.15;
}
.metric-sub {
    font-size: 0.78rem;
    color: #64748B;
    margin-top: 0.25rem;
}

/* Developer Progress Card */
.dev-card {
    background: #111827;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 8px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.9rem;
}
.dev-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.7rem;
}
.dev-member {
    display: flex;
    align-items: center;
    gap: 0.8rem;
}
.dev-avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: #1E293B;
    border: 1px solid rgba(255, 255, 255, 0.15);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.82rem;
    color: #818CF8;
}
.dev-title {
    font-size: 0.95rem;
    font-weight: 600;
    color: #F8FAFC;
    margin: 0;
}
.dev-subtitle {
    font-size: 0.78rem;
    color: #94A3B8;
    margin: 0;
}
.dev-status-badge {
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}
.badge-completed {
    background: rgba(16, 185, 129, 0.15);
    color: #34D399;
    border: 1px solid rgba(16, 185, 129, 0.3);
}
.badge-testing {
    background: rgba(59, 130, 246, 0.15);
    color: #60A5FA;
    border: 1px solid rgba(59, 130, 246, 0.3);
}
.badge-progress {
    background: rgba(245, 158, 11, 0.15);
    color: #FBBF24;
    border: 1px solid rgba(245, 158, 11, 0.3);
}

/* Stage Status Cards */
.stage-slot {
    background: #111827;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-top: 3px solid #6366F1;
    border-radius: 6px;
    padding: 0.65rem 0.8rem;
    min-height: 85px;
}
.stage-slot-name {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    color: #94A3B8;
    margin-bottom: 0.3rem;
}
.stage-slot-content {
    font-size: 0.88rem;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 500;
    color: #F1F5F9;
    word-break: break-all;
}

/* Table overrides */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 6px !important;
}

/* Clean Button overrides */
.stButton > button {
    border-radius: 6px !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
    transition: all 0.12s ease-in-out !important;
}
</style>
"""


def inject_theme() -> None:
    """Inject engineering theme CSS into Streamlit document."""
    st.markdown(THEME_CSS, unsafe_allow_html=True)
