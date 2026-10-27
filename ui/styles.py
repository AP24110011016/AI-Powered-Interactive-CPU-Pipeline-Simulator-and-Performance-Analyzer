"""CSS for the dashboard (cards, banner, legend, status indicators).

Professional, high-contrast, theme-aware styling designed for clarity and responsive usage.
"""

import streamlit as st

CSS = """
<style>
.block-container {
    padding-top: 1.2rem;
    padding-bottom: 2.5rem;
    max-width: 1300px;
}

/* Header Banner */
.hero {
    padding: 1.2rem 1.6rem;
    border-radius: 14px;
    color: #ffffff;
    margin-bottom: 1.1rem;
    background: linear-gradient(135deg, #1E293B 0%, #1E40AF 50%, #4338CA 100%);
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.12);
}
.hero h1 {
    margin: 0;
    font-size: 1.85rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: #ffffff;
}
.hero p {
    margin: 0.35rem 0 0;
    opacity: 0.92;
    font-size: 0.98rem;
    line-height: 1.45;
}

/* Stage Cards */
.stage-card {
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-top: 4px solid var(--accent);
    border-radius: 10px;
    padding: 0.75rem 0.85rem;
    background: rgba(148, 163, 184, 0.05);
    min-height: 7.2rem;
    margin-bottom: 0.5rem;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stage-card:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
}
.stage-badge {
    display: inline-block;
    font-weight: 700;
    font-size: 0.75rem;
    color: #ffffff;
    background: var(--accent);
    border-radius: 6px;
    padding: 0.1rem 0.55rem;
    margin-bottom: 0.35rem;
}
.stage-title {
    font-weight: 600;
    font-size: 0.88rem;
    margin-bottom: 0.2rem;
}
.stage-body {
    font-size: 0.86rem;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-weight: 500;
    word-break: break-word;
}
.stage-desc {
    font-size: 0.76rem;
    opacity: 0.75;
    margin-top: 0.25rem;
    line-height: 1.25;
}

/* State Modifiers */
.stage-card.stalled {
    border-top-color: #EF4444;
    background: rgba(239, 68, 68, 0.09);
}
.stage-card.flushed {
    border-top-color: #6B7280;
    background: rgba(107, 114, 128, 0.08);
}
.stage-card.bubble {
    opacity: 0.65;
    border-style: dashed;
}

/* Cycle Inspector Callout Box */
.cycle-box {
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 10px;
    padding: 0.9rem 1.1rem;
    background: rgba(148, 163, 184, 0.04);
    margin: 0.75rem 0;
}

/* Legend items */
.legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem 1rem;
    margin: 0.3rem 0 0.8rem;
    font-size: 0.84rem;
}
.legend-item {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
}
.legend-dot {
    width: 0.8rem;
    height: 0.8rem;
    border-radius: 3px;
    display: inline-block;
}

/* Pedagogical note lines */
.note-line {
    font-size: 0.9rem;
    margin: 0.2rem 0;
    padding: 0.25rem 0.5rem;
    border-radius: 6px;
    background: rgba(148, 163, 184, 0.07);
}

/* Small screen tweaks */
@media (max-width: 768px) {
    .hero { padding: 1rem; }
    .hero h1 { font-size: 1.45rem; }
    .hero p { font-size: 0.9rem; }
    .stage-card { min-height: auto; }
}
</style>
"""


def inject_styles() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
