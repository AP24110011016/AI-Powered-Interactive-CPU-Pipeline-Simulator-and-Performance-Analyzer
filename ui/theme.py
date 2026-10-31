"""Glassmorphism Cyber-Aurora Theme and Design System.

Frosted glass aesthetic:
- Translucent backdrop filters: blur(20px) saturate(190%)
- Luminous cyber colors (Neon Cyan, Ultraviolet, Toxic Emerald, Solar Amber, Hot Magenta)
- Zero routine corporate blue/white
- Glowing borders and interactive state feedback
"""

from __future__ import annotations

import streamlit as st

THEME_CSS = """
<style>
/* ---------------- Google Fonts ---------------- */
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

/* ---------------- Global App Background (Cosmic Aurora Glass) ---------------- */
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    font-size: 14px;
    color: #F8FAFC !important;
}

code, kbd, samp, pre {
    font-family: 'JetBrains Mono', Consolas, monospace !important;
    font-size: 13px !important;
}

.stApp {
    background-color: #080611 !important;
    background-image:
        radial-gradient(circle at 10% 15%, rgba(176, 38, 255, 0.16) 0%, transparent 45%),
        radial-gradient(circle at 90% 85%, rgba(0, 245, 160, 0.14) 0%, transparent 45%),
        radial-gradient(circle at 50% 40%, rgba(0, 242, 254, 0.08) 0%, transparent 55%),
        radial-gradient(circle at 75% 20%, rgba(255, 0, 127, 0.10) 0%, transparent 50%) !important;
    background-attachment: fixed !important;
}

.block-container {
    padding-top: 1.0rem !important;
    padding-bottom: 2.5rem !important;
    max-width: 1440px !important;
}

/* ---------------- Frosted Glass Sidebar ---------------- */
[data-testid="stSidebar"] {
    background: rgba(12, 9, 26, 0.78) !important;
    backdrop-filter: blur(24px) saturate(200%) !important;
    -webkit-backdrop-filter: blur(24px) saturate(200%) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 8px 0 32px rgba(0, 0, 0, 0.6) !important;
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 12px !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    color: #00F2FE !important;
}

/* ---------------- Glassmorphic Pro Header Banner ---------------- */
.pro-banner {
    background: rgba(22, 17, 44, 0.68) !important;
    backdrop-filter: blur(20px) saturate(200%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(200%) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-left: 5px solid #00F2FE !important;
    border-radius: 14px !important;
    padding: 1.15rem 1.6rem !important;
    margin-bottom: 1.25rem !important;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.45), 0 0 25px rgba(0, 242, 254, 0.15) !important;
}

.pro-banner-title {
    font-size: 1.65rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em !important;
    margin: 0 !important;
    background: linear-gradient(135deg, #00F2FE 0%, #B026FF 50%, #FF007F 100%) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
}

.pro-banner-desc {
    font-size: 0.9rem !important;
    color: #CBD5E1 !important;
    margin: 0.25rem 0 0 0 !important;
    font-weight: 500 !important;
}

.pro-banner-badge {
    background: rgba(176, 38, 255, 0.2) !important;
    color: #D946EF !important;
    border: 1px solid rgba(176, 38, 255, 0.4) !important;
    box-shadow: 0 0 15px rgba(176, 38, 255, 0.25) !important;
    padding: 0.35rem 0.85rem !important;
    border-radius: 8px !important;
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em !important;
}

/* ---------------- Frosted Glass Metric KPI Cards ---------------- */
.metric-card {
    background: rgba(22, 17, 44, 0.62) !important;
    backdrop-filter: blur(18px) saturate(190%) !important;
    -webkit-backdrop-filter: blur(18px) saturate(190%) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.12) !important;
    border-radius: 12px !important;
    padding: 0.95rem 1.15rem !important;
    margin-bottom: 0.8rem !important;
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease !important;
}

.metric-card:hover {
    transform: translateY(-2px);
    border-color: rgba(0, 242, 254, 0.45) !important;
    box-shadow: 0 12px 35px rgba(0, 242, 254, 0.2), inset 0 1px 0 rgba(255, 255, 255, 0.25) !important;
}

.metric-label {
    font-size: 0.78rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
    color: #94A3B8 !important;
    margin-bottom: 0.3rem !important;
}

.metric-value {
    font-size: 1.65rem !important;
    font-weight: 800 !important;
    line-height: 1.15 !important;
    letter-spacing: -0.01em !important;
}

.metric-sub {
    font-size: 0.8rem !important;
    color: #64748B !important;
    margin-top: 0.3rem !important;
    font-weight: 500 !important;
}

/* ---------------- Luminous Stage Slot Cards ---------------- */
.stage-slot {
    background: rgba(18, 14, 36, 0.75) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-top: 3.5px solid #00F2FE !important;
    border-radius: 10px !important;
    padding: 0.75rem 0.9rem !important;
    min-height: 90px !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35) !important;
    transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}

.stage-slot:hover {
    transform: translateY(-1px);
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.5) !important;
}

.stage-slot-name {
    font-size: 0.75rem !important;
    font-weight: 800 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
    color: #CBD5E1 !important;
    margin-bottom: 0.35rem !important;
}

.stage-slot-content {
    font-size: 0.9rem !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 600 !important;
    color: #F8FAFC !important;
    word-break: break-all !important;
}

/* ---------------- Frosted Glass Developer Cards ---------------- */
.dev-card {
    background: rgba(22, 17, 44, 0.65) !important;
    backdrop-filter: blur(18px) saturate(190%) !important;
    -webkit-backdrop-filter: blur(18px) saturate(190%) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
    border-radius: 12px !important;
    padding: 1.1rem 1.35rem !important;
    margin-bottom: 1.0rem !important;
}

.dev-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.75rem;
}

.dev-member {
    display: flex;
    align-items: center;
    gap: 0.9rem;
}

.dev-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: linear-gradient(135deg, rgba(176, 38, 255, 0.3) 0%, rgba(0, 242, 254, 0.3) 100%);
    border: 1.5px solid rgba(255, 255, 255, 0.25);
    box-shadow: 0 0 15px rgba(0, 242, 254, 0.2);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.88rem;
    color: #FFFFFF;
}

.dev-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #F8FAFC;
    margin: 0;
}

.dev-subtitle {
    font-size: 0.82rem;
    color: #94A3B8;
    margin: 0.15rem 0 0 0;
}

.dev-status-badge {
    padding: 0.25rem 0.75rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.badge-completed {
    background: rgba(0, 245, 160, 0.15) !important;
    color: #00FF87 !important;
    border: 1px solid rgba(0, 245, 160, 0.35) !important;
    box-shadow: 0 0 12px rgba(0, 245, 160, 0.2) !important;
}

/* ---------------- Neon Glass Buttons ---------------- */
.stButton > button {
    background: linear-gradient(135deg, rgba(176, 38, 255, 0.85) 0%, rgba(255, 0, 127, 0.85) 100%) !important;
    backdrop-filter: blur(14px) !important;
    border: 1px solid rgba(255, 255, 255, 0.25) !important;
    box-shadow: 0 4px 18px rgba(176, 38, 255, 0.35) !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    border-radius: 8px !important;
    font-size: 0.88rem !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    transform: translateY(-1.5px) !important;
    box-shadow: 0 6px 25px rgba(255, 0, 127, 0.55), 0 0 15px rgba(176, 38, 255, 0.4) !important;
    border-color: rgba(255, 255, 255, 0.5) !important;
}

/* ---------------- Frosted Glass Inputs & Terminal Textarea ---------------- */
.stTextArea textarea {
    background: rgba(9, 7, 20, 0.85) !important;
    backdrop-filter: blur(14px) !important;
    border: 1px solid rgba(176, 38, 255, 0.35) !important;
    border-radius: 10px !important;
    color: #00FF87 !important;
    font-family: 'JetBrains Mono', monospace !important;
    box-shadow: inset 0 2px 8px rgba(0, 0, 0, 0.7) !important;
    font-size: 13.5px !important;
}

.stTextArea textarea:focus {
    border-color: #00F2FE !important;
    box-shadow: 0 0 18px rgba(0, 242, 254, 0.35), inset 0 2px 8px rgba(0, 0, 0, 0.7) !important;
}

.stTextInput input {
    background: rgba(12, 10, 25, 0.8) !important;
    backdrop-filter: blur(14px) !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
    border-radius: 8px !important;
    color: #F8FAFC !important;
    box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.6) !important;
}

.stTextInput input:focus {
    border-color: #00F2FE !important;
    box-shadow: 0 0 15px rgba(0, 242, 254, 0.3) !important;
}

/* ---------------- Frosted Glass Expanders & Containers ---------------- */
[data-testid="stExpander"] {
    background: rgba(18, 14, 38, 0.6) !important;
    backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 10px !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3) !important;
}

/* ---------------- Modern Glass Tabs ---------------- */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(15, 12, 32, 0.65) !important;
    backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px !important;
    padding: 0.3rem !important;
    gap: 0.4rem !important;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 7px !important;
    color: #94A3B8 !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    padding: 0.45rem 1.0rem !important;
    border: none !important;
    background: transparent !important;
    transition: all 0.15s ease !important;
}

.stTabs [data-baseweb="tab"]:hover {
    color: #FFFFFF !important;
    background: rgba(255, 255, 255, 0.06) !important;
}

.stTabs [aria-selected="true"] {
    color: #00F2FE !important;
    background: rgba(0, 242, 254, 0.15) !important;
    border: 1px solid rgba(0, 242, 254, 0.35) !important;
    box-shadow: 0 0 15px rgba(0, 242, 254, 0.2) !important;
}

/* ---------------- Data Tables ---------------- */
[data-testid="stDataFrame"] {
    background: rgba(14, 11, 28, 0.7) !important;
    backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 10px !important;
    box-shadow: 0 6px 24px rgba(0, 0, 0, 0.35) !important;
}
</style>
"""


def inject_theme() -> None:
    """Inject glassmorphic cyber-aurora theme CSS into the Streamlit session."""
    st.markdown(THEME_CSS, unsafe_allow_html=True)
