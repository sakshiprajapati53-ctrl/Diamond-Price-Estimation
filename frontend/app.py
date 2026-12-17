import streamlit as st
import textwrap
from pathlib import Path
import joblib
import pandas as pd


# MODEL LOADING----------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "diamond_price_model.joblib"


@st.cache_resource
def load_model():
    model = joblib.load(MODEL_PATH)
    return model

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="DIAMOND IQ ◇ | The Art of Diamond Valuation",
    page_icon="◇",
    layout="wide",
    initial_sidebar_state="collapsed"
)
# ---------------- LOAD MODEL ----------------

model = load_model()

# ---------------- CUSTOM CSS ----------------
st.markdown(textwrap.dedent("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400&display=swap');

:root {
    --cream: #F6F1E9;
    --beige: #E9DFD2;
    --taupe: #9B8D7D;
    --bronze: #8D7762;
    --ink: #292722;
}

/* Base App & Subtle Paper Grain Texture */
.stApp {
    background-color: #F6F1E9;
    background-image: radial-gradient(rgba(141, 119, 98, 0.06) 1px, transparent 0);
    background-size: 24px 24px;
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

header, footer, #MainMenu {
    visibility: hidden;
}

/* Full-balanced container so sides don't look overly empty */
.block-container {
    max-width: 1440px;
    width: 94%;
    padding-top: 2rem;
    padding-bottom: 3.5rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    font-weight: 400 !important;
    color: #292722;
}

p, label {
    font-family: 'DM Sans', sans-serif;
}

/* Brand Header */
.brand {
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    letter-spacing: 5px;
    color: #292722;
    line-height: 1.1;
}

.brand-sub {
    font-size: 10px;
    letter-spacing: 3px;
    color: #8D8174;
    text-transform: uppercase;
    margin-top: 4px;
}

.nav-label {
    font-family: 'DM Sans', sans-serif;
    color: #70675D;
    font-size: 11px;
    letter-spacing: 2px;
    text-align: right;
    padding-top: 12px;
    white-space: nowrap;
}

/* Hero Copy */
.eyebrow {
    color: #8D7C69;
    font-size: 11px;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin-bottom: 20px;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(44px, 5vw, 68px);
    line-height: 1.12;
    font-weight: 400;
    letter-spacing: -1.5px;
    color: #292722;
}

.hero-title em {
    color: #8D7762;
    font-style: italic;
    font-weight: 400;
}

.hero-description {
    color: #6E675F;
    font-size: 15px;
    line-height: 1.85;
    margin-top: 22px;
    max-width: 480px;
}

/* Primary Action Button */
div.stButton > button {
    border-radius: 30px;
    border: 1px solid #292722;
    background: #292722;
    color: #FFFFFF;
    padding: 12px 28px;
    font-family: 'DM Sans', sans-serif;
    font-size: 12.5px;
    font-weight: 500;
    letter-spacing: 1.2px;
    transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1);
    white-space: nowrap;
}

div.stButton > button:hover {
    background: #8D7762;
    border-color: #8D7762;
    color: #FFFFFF;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(41, 39, 34, 0.14);
}

/* Boxed Pill Buttons for Top-Right Navigation */
div[data-testid="stHorizontalBlock"]:first-of-type div.stButton > button {
    background: rgba(255, 255, 255, 0.68) !important;
    border: 1px solid rgba(41, 39, 34, 0.25) !important;
    border-radius: 10px !important;
    color: #292722 !important;
    padding: 8px 16px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    letter-spacing: 0.6px !important;
    box-shadow: 0 2px 8px rgba(41, 39, 34, 0.04) !important;
    width: 100% !important;
}

div[data-testid="stHorizontalBlock"]:first-of-type div.stButton > button:hover {
    background: #292722 !important;
    border-color: #292722 !important;
    color: #F6F1E9 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 5px 14px rgba(41, 39, 34, 0.12) !important;
}

/* ---------------- SOFT GLASS DIAMOND WITH MOTION ---------------- */
.diamond-showcase {
    position: relative;
    width: 100%;
    height: 440px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.diamond-aura {
    position: absolute;
    width: 340px;
    height: 340px;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        rgba(255, 255, 255, 0.92) 0%,
        rgba(224, 242, 254, 0.38) 42%,
        rgba(233, 223, 210, 0.22) 65%,
        transparent 78%
    );
    filter: blur(18px);
    pointer-events: none;
}

.glass-diamond-float {
    position: relative;
    z-index: 2;
    animation: diamondDrift 5.8s ease-in-out infinite;
    transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1), filter 0.5s ease;
    filter: drop-shadow(0 20px 28px rgba(41, 39, 34, 0.11))
            drop-shadow(0 0 12px rgba(255, 255, 255, 0.9));
    cursor: pointer;
}

.glass-diamond-float:hover {
    transform: scale(1.04);
    filter: drop-shadow(0 26px 34px rgba(41, 39, 34, 0.16))
            drop-shadow(0 0 18px rgba(255, 255, 255, 1));
}

/* Smooth floating + subtle pendulum tilt */
@keyframes diamondDrift {
    0% {
        transform: translate(0px, 0px) rotate(-3deg);
    }
    50% {
        transform: translate(6px, -12px) rotate(3deg);
    }
    100% {
        transform: translate(0px, 0px) rotate(-3deg);
    }
}

/* Sliding highlight sweep across the facets */
.light-beam {
    animation: beamSweep 4.2s ease-in-out infinite;
}

@keyframes beamSweep {
    0% {
        transform: translateX(-150px);
        opacity: 0;
    }
    25% {
        opacity: 0.85;
    }
    75% {
        opacity: 0.85;
    }
    100% {
        transform: translateX(170px);
        opacity: 0;
    }
}

.diamond-shadow {
    margin-top: 8px;
    width: 150px;
    height: 16px;
    border-radius: 50%;
    background: radial-gradient(
        ellipse at center,
        rgba(41, 39, 34, 0.18) 0%,
        rgba(41, 39, 34, 0.06) 55%,
        transparent 78%
    );
    filter: blur(5px);
    animation: shadowSync 5.8s ease-in-out infinite;
}

@keyframes shadowSync {
    0%, 100% {
        transform: translateX(0px) scale(1.04);
        opacity: 0.85;
    }
    50% {
        transform: translateX(6px) scale(0.84);
        opacity: 0.5;
    }
}

/* ---------------- INTERACTIVE FOUR Cs GLASS CARDS ---------------- */
.glass-card {
    background: rgba(255, 255, 255, 0.52);
    border: 1px solid rgba(255, 255, 255, 0.88);
    border-radius: 18px;
    padding: 24px 20px;
    box-shadow: 0 10px 32px rgba(105, 91, 73, 0.06);
    backdrop-filter: blur(15px);
    text-align: center;
    min-height: 185px;
    transition: all 0.35s cubic-bezier(0.22, 1, 0.36, 1);
    cursor: default;
}

.glass-card:hover {
    transform: translateY(-6px);
    background: rgba(255, 255, 255, 0.78);
    border-color: rgba(141, 119, 98, 0.45);
    box-shadow: 0 18px 40px rgba(105, 91, 73, 0.11);
}

.card-num {
    color: #9B8D7D;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.card-icon {
    margin: 0 auto 10px auto;
    height: 30px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.glass-card h3 {
    font-family: 'Playfair Display', serif !important;
    font-size: 22px;
    margin: 0 0 6px 0;
}

.card-sub {
    color: #777067;
    font-size: 12.5px;
    margin: 0;
}

.card-detail {
    max-height: 0;
    opacity: 0;
    overflow: hidden;
    font-size: 11.5px;
    line-height: 1.5;
    color: #8D7762;
    margin-top: 0;
    transition: all 0.35s ease;
}

.glass-card:hover .card-detail {
    max-height: 60px;
    opacity: 1;
    margin-top: 10px;
    padding-top: 8px;
    border-top: 1px solid rgba(155, 141, 125, 0.2);
}

.section-label {
    color: #9B8D7D;
    font-size: 10px;
    letter-spacing: 3.5px;
    text-transform: uppercase;
}

.bottom-note {
    text-align: center;
    color: #9B8D7D;
    font-size: 10px;
    letter-spacing: 4px;
    padding-top: 38px;
}

hr {
    border-color: rgba(155, 141, 125, 0.2);
    margin-top: 0.8rem;
    margin-bottom: 1.2rem;
}

/* =============== CLEAN ESTIMATOR FORM =============== */

.estimator-heading {
    font-family: 'Playfair Display', serif;
    font-size: clamp(32px, 3.8vw, 46px);
    color: #292722;
    line-height: 1.2;
    margin-bottom: 10px;
}

.estimator-heading em {
    color: #8D7762;
    font-style: italic;
}

.estimator-description {
    color: #6E675F;
    font-size: 14.5px;
    line-height: 1.8;
    margin-bottom: 22px;
    max-width: 660px;
}

.bento-kicker {
    font-family: 'DM Sans', sans-serif;
    color: #8D7762;
    font-size: 10.5px;
    font-weight: 600;
    letter-spacing: 2.4px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.bento-sub {
    color: #777067;
    font-size: 12.5px;
    margin-top: -6px;
    margin-bottom: 14px;
}

/* Single unified editorial card for the form */
div[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.58) !important;
    border: 1px solid rgba(41, 39, 34, 0.12) !important;
    border-radius: 22px !important;
    padding: 26px 30px !important;
    box-shadow: 0 12px 32px rgba(105, 91, 73, 0.06) !important;
    backdrop-filter: blur(14px);
}

div[data-testid="stForm"] label {
    color: #4A4239 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

/* Light warm-ivory dropdowns matching the card */
div[data-testid="stForm"] [data-baseweb="select"] > div,
div[data-testid="stForm"] [data-baseweb="select"] div,
div[data-testid="stForm"] [data-baseweb="select"] input {
    background-color: #FAF7F2 !important;
    color: #292722 !important;
    border-color: #DDD2C5 !important;
    border-radius: 12px !important;
}

div[data-testid="stForm"] [data-baseweb="select"] span,
div[data-testid="stForm"] [data-baseweb="select"] svg {
    color: #292722 !important;
    fill: #292722 !important;
}

/* Crisp, legible slider values without muddy backgrounds */
div[data-testid="stForm"] [data-testid="stSlider"] [data-testid="stThumbValue"] {
    background: transparent !important;
    color: #292722 !important;
    font-weight: 600 !important;
}

/* Live profile summary bar */
.spec-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    background: rgba(246, 241, 233, 0.9);
    border: 1px solid rgba(141, 119, 98, 0.22);
    border-radius: 14px;
    padding: 12px 14px;
    margin: 16px 0 18px 0;
    font-size: 12px;
    color: #292722;
}

.spec-chip {
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid rgba(41, 39, 34, 0.11);
    border-radius: 999px;
    padding: 4px 10px;
    white-space: nowrap;
}

/* Primary submit button */
div[data-testid="stForm"] button[kind="primaryFormSubmit"],
div[data-testid="stForm"] button {
    min-height: 48px !important;
    border-radius: 14px !important;
    background-color: #292722 !important;
    border: 1px solid #292722 !important;
    color: #FFFFFF !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
}

div[data-testid="stForm"] button:hover {
    background-color: #8D7762 !important;
    border-color: #8D7762 !important;
    color: #FFFFFF !important;
}

.captured-summary {
    background: rgba(255, 255, 255, 0.78);
    border: 1px solid rgba(141, 119, 98, 0.35);
    border-radius: 16px;
    padding: 16px 20px;
    margin-top: 14px;
    color: #292722;
    font-size: 14px;
}

/* Guaranteed high-contrast Estimated Value card */
.price-result-card {
    background: linear-gradient(135deg, #FFFFFF, #F3ECE2) !important;
    border: 1px solid #C9BBAA !important;
    border-radius: 22px !important;
    padding: 32px 24px !important;
    text-align: center !important;
    box-shadow: 0 12px 32px rgba(41, 39, 34, 0.08) !important;
    margin-bottom: 24px !important;
}

.price-result-label {
    color: #8D7762 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 11px !important;
    font-weight: 600 !important;
    letter-spacing: 3.5px !important;
    text-transform: uppercase !important;
    margin-bottom: 10px !important;
}

.price-result-value {
    color: #292722 !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 54px !important;
    font-weight: 500 !important;
    line-height: 1.1 !important;
    margin: 0 !important;
}

.price-result-sub {
    color: #6E675F !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    margin-top: 12px !important;
}

/* Force ALL nested st.metric label and value text to be crisp */
[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.85) !important;
    border: 1px solid rgba(41, 39, 34, 0.14) !important;
    border-radius: 14px !important;
    padding: 14px 16px !important;
}

[data-testid="stMetricLabel"] label,
[data-testid="stMetricLabel"] p,
[data-testid="stMetricLabel"] span,
[data-testid="stMetricLabel"] div {
    color: #7A6552 !important;
    opacity: 1 !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
}

[data-testid="stMetricValue"] label,
[data-testid="stMetricValue"] p,
[data-testid="stMetricValue"] span,
[data-testid="stMetricValue"] div {
    color: #292722 !important;
    opacity: 1 !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 26px !important;
}
</style>
""").strip(), unsafe_allow_html=True)


# ---------------- SOFT GLASS SVG DIAMOND ----------------
def render_glass_diamond():
    diamond_svg = textwrap.dedent("""
<div class="diamond-showcase">
<div class="diamond-aura"></div>
<div class="glass-diamond-float">
<svg width="340" height="310" viewBox="0 0 360 330" fill="none" xmlns="http://www.w3.org/2000/svg">
<defs>
<clipPath id="softDiamondClip">
<polygon points="105,52 255,52 325,118 180,305 35,118"/>
</clipPath>

<linearGradient id="crystalBase" x1="40" y1="30" x2="320" y2="300" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92"/>
<stop offset="45%" stop-color="#E2E8F0" stop-opacity="0.48"/>
<stop offset="100%" stop-color="#94A3B8" stop-opacity="0.35"/>
</linearGradient>

<linearGradient id="tableGlass" x1="110" y1="45" x2="250" y2="105" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.98"/>
<stop offset="60%" stop-color="#F1F5F9" stop-opacity="0.68"/>
<stop offset="100%" stop-color="#CBD5E1" stop-opacity="0.48"/>
</linearGradient>

<linearGradient id="leftCrown" x1="40" y1="60" x2="140" y2="120" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.88"/>
<stop offset="100%" stop-color="#CBD5E1" stop-opacity="0.34"/>
</linearGradient>

<linearGradient id="rightCrown" x1="220" y1="50" x2="320" y2="120" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.80"/>
<stop offset="100%" stop-color="#94A3B8" stop-opacity="0.38"/>
</linearGradient>

<linearGradient id="pavilionLeft" x1="40" y1="120" x2="180" y2="305" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#CBD5E1" stop-opacity="0.55"/>
<stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.25"/>
<stop offset="100%" stop-color="#64748B" stop-opacity="0.48"/>
</linearGradient>

<linearGradient id="pavilionCenter" x1="140" y1="120" x2="220" y2="305" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.86"/>
<stop offset="50%" stop-color="#E2E8F0" stop-opacity="0.38"/>
<stop offset="100%" stop-color="#475569" stop-opacity="0.42"/>
</linearGradient>

<linearGradient id="pavilionRight" x1="220" y1="120" x2="320" y2="305" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#94A3B8" stop-opacity="0.48"/>
<stop offset="55%" stop-color="#E0F2FE" stop-opacity="0.32"/>
<stop offset="100%" stop-color="#334155" stop-opacity="0.52"/>
</linearGradient>

<linearGradient id="prismFire" x1="80" y1="115" x2="270" y2="240" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#38BDF8" stop-opacity="0.24"/>
<stop offset="50%" stop-color="#FDE68A" stop-opacity="0.22"/>
<stop offset="100%" stop-color="#F472B6" stop-opacity="0.20"/>
</linearGradient>

<linearGradient id="sweepGrad" x1="0" y1="0" x2="1" y2="1">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
<stop offset="48%" stop-color="#FFFFFF" stop-opacity="0.82"/>
<stop offset="52%" stop-color="#E0F2FE" stop-opacity="0.88"/>
<stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
</linearGradient>
</defs>

<g clip-path="url(#softDiamondClip)">
<polygon points="105,52 255,52 325,118 180,305 35,118" fill="url(#crystalBase)"/>
<polygon points="105,52 255,52 232,96 128,96" fill="url(#tableGlass)"/>
<polygon points="105,52 128,96 76,118 35,118" fill="url(#leftCrown)"/>
<polygon points="128,96 180,118 76,118" fill="#FFFFFF" fill-opacity="0.68"/>
<polygon points="128,96 232,96 180,118" fill="#E2E8F0" fill-opacity="0.48"/>
<polygon points="232,96 284,118 180,118" fill="#FFFFFF" fill-opacity="0.75"/>
<polygon points="255,52 325,118 284,118 232,96" fill="url(#rightCrown)"/>
<polygon points="35,118 325,118 321,125 39,125" fill="#FFFFFF" fill-opacity="0.78"/>
<polygon points="39,125 96,125 180,305" fill="url(#pavilionLeft)"/>
<polygon points="96,125 148,125 180,305" fill="#FFFFFF" fill-opacity="0.50"/>
<polygon points="148,125 212,125 180,305" fill="url(#pavilionCenter)"/>
<polygon points="212,125 264,125 180,305" fill="url(#prismFire)"/>
<polygon points="264,125 321,125 180,305" fill="url(#pavilionRight)"/>
<polygon points="128,96 180,125 96,125" fill="#FFFFFF" fill-opacity="0.38"/>
<polygon points="232,96 264,125 180,125" fill="#E0F2FE" fill-opacity="0.42"/>

<!-- Animated Light Sweep Across Facets -->
<rect class="light-beam" x="60" y="25" width="80" height="300" transform="rotate(-24 100 165)" fill="url(#sweepGrad)"/>
</g>

<!-- Crisp Optical Facet Edges -->
<g stroke="#FFFFFF" stroke-opacity="0.84" stroke-width="0.9" stroke-linejoin="round">
<polygon points="105,52 255,52 325,118 321,125 180,305 39,125 35,118"/>
<line x1="105" y1="52" x2="128" y2="96"/>
<line x1="255" y1="52" x2="232" y2="96"/>
<line x1="128" y1="96" x2="232" y2="96"/>
<line x1="128" y1="96" x2="76" y2="118"/>
<line x1="128" y1="96" x2="180" y2="118"/>
<line x1="232" y1="96" x2="180" y2="118"/>
<line x1="232" y1="96" x2="284" y2="118"/>
<line x1="35" y1="118" x2="325" y2="118"/>
<line x1="39" y1="125" x2="321" y2="125"/>
<line x1="96" y1="125" x2="180" y2="305"/>
<line x1="148" y1="125" x2="180" y2="305"/>
<line x1="212" y1="125" x2="180" y2="305"/>
<line x1="264" y1="125" x2="180" y2="305"/>
</g>
</svg>
</div>
<div class="diamond-shadow"></div>
</div>
""").strip()
    st.markdown(diamond_svg, unsafe_allow_html=True)


# ---------------- NAVIGATION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "Home"


def navigate(page):
    st.session_state.page = page


# ---------------- TOP NAVBAR ----------------
nav1, nav2, nav3 = st.columns([2.2, 1.3, 1.5])

with nav1:
    st.markdown(textwrap.dedent("""
<div class="brand">◇ DIAMOND IQ</div>
<div class="brand-sub">The art of diamond valuation</div>
""").strip(), unsafe_allow_html=True)

with nav2:
    st.markdown('<div class="nav-label">ANALYZE · ESTIMATE · DISCOVER</div>', unsafe_allow_html=True)

with nav3:
    n1, n2, n3 = st.columns(3, gap="small")
    with n1:
        if st.button("Home", key="home_nav", use_container_width=True):
            navigate("Home")
    with n2:
        if st.button("Estimate", key="estimate_nav", use_container_width=True):
            navigate("Estimate")
    with n3:
        if st.button("About", key="about_nav", use_container_width=True):
            navigate("About")

st.markdown("<hr>", unsafe_allow_html=True)


# ---------------- HOMEPAGE ----------------
if st.session_state.page == "Home":

    left, right = st.columns([1.1, 1.1], gap="large")

    # LEFT COLUMN - HERO COPY
    with left:
        st.write("")
        st.markdown(textwrap.dedent("""
<div class="eyebrow">THE ART OF DIAMOND VALUATION</div>
<div class="hero-title">
A diamond is<br>
more than a stone.<br>
<em>It's a story of value.</em>
</div>
<div class="hero-description">
Discover the estimated worth of your diamond
through the power of machine learning.
Precision meets elegance in every valuation.
</div>
""").strip(), unsafe_allow_html=True)

        st.write("")

        if st.button("START ESTIMATING   →", key="hero_estimate"):
            navigate("Estimate")

        st.write("")
        st.markdown('<div class="section-label">PRECISION · TRANSPARENCY · INTELLIGENCE</div>', unsafe_allow_html=True)

    # RIGHT COLUMN - MOVING SOFT GLASS DIAMOND
    with right:
        render_glass_diamond()

    # FOUR Cs SECTION
    st.write("")
    st.markdown(
        '<div class="section-label" style="text-align:center;">UNDERSTANDING THE FOUR Cs</div>',
        unsafe_allow_html=True
    )
    st.write("")

    c1, c2, c3, c4 = st.columns(4, gap="medium")

    cards = [
        (
            "01",
            "Cut",
            "The sparkle and brilliance",
            "Determines how light refracts through the facets—the single greatest driver of fire.",
            '<svg width="28" height="24" viewBox="0 0 28 24" fill="none"><polygon points="7,3 21,3 26,9 14,22 2,9" stroke="#8D7762" stroke-width="1.3"/><line x1="2" y1="9" x2="26" y2="9" stroke="#8D7762" stroke-width="1.1"/><polyline points="7,3 10,9 14,22 18,9 21,3" stroke="#8D7762" stroke-width="1.1"/></svg>'
        ),
        (
            "02",
            "Color",
            "The natural hue",
            "Graded from D (pure colorless) to Z (warm light yellow or brown tint).",
            '<svg width="64" height="24" viewBox="0 0 64 24" fill="none"><defs><linearGradient id="dzScale" x1="4" y1="12" x2="60" y2="12" gradientUnits="userSpaceOnUse"><stop offset="0%" stop-color="#FFFFFF"/><stop offset="55%" stop-color="#F5EFE6"/><stop offset="100%" stop-color="#DFC99B"/></linearGradient></defs><rect x="4" y="8" width="56" height="8" rx="4" fill="url(#dzScale)" stroke="#8D7762" stroke-width="1.1"/></svg>'
        ),
        (
            "03",
            "Clarity",
            "The inner purity",
            "Measures microscopic natural inclusions from Flawless (FL) to Included (I3).",
            '<svg width="28" height="24" viewBox="0 0 28 24" fill="none"><circle cx="12" cy="11" r="7" stroke="#8D7762" stroke-width="1.3"/><line x1="17.5" y1="16.5" x2="23" y2="21" stroke="#8D7762" stroke-width="1.5" stroke-linecap="round"/><path d="M9 8.5C10 7.5 11.5 7.2 13 7.5" stroke="#8D7762" stroke-width="1.1" stroke-linecap="round"/></svg>'
        ),
        (
            "04",
            "Carat",
            "The weight of a diamond",
            "One metric carat equals 200 milligrams; price scales exponentially with rarity.",
            '<svg width="44" height="24" viewBox="0 0 44 24" fill="none"><circle cx="12" cy="14" r="4" stroke="#8D7762" stroke-width="1.2"/><circle cx="28" cy="12" r="7.5" stroke="#8D7762" stroke-width="1.3"/></svg>'
        ),
    ]

    for col, (num, title, subtitle, detail, icon_svg) in zip([c1, c2, c3, c4], cards):
        with col:
            st.markdown(textwrap.dedent(f"""
<div class="glass-card">
<div class="card-num">{num}</div>
<div class="card-icon">{icon_svg}</div>
<h3>{title}</h3>
<p class="card-sub">{subtitle}</p>
<div class="card-detail">{detail}</div>
</div>
""").strip(), unsafe_allow_html=True)

    st.markdown('<div class="bottom-note">POWERED BY ADVANCED MACHINE LEARNING</div>', unsafe_allow_html=True)


# ---------------- ESTIMATE PAGE ----------------
elif st.session_state.page == "Estimate":

    st.markdown(
        '<div class="eyebrow">THE DIAMOND VALUATION EXPERIENCE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="estimator-heading">'
        'Every Diamond has a value.<br>'
        '<em>Let’s discover yours.</em></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="estimator-description">'
        'Configure the Four Cs and physical proportions in a structured bento workspace '
        'built for your diamond valuation model.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.form("diamond_estimator_form"):
        left_bento, right_bento = st.columns([1.05, 1.15], gap="large")

        # -------- LEFT BENTO: 01 THE FOUR CS --------
        with left_bento:
            st.markdown('<div class="bento-kicker">01 · THE FOUR CS</div>', unsafe_allow_html=True)

            carat = st.slider(
                "Carat weight",
                min_value=0.20,
                max_value=5.01,
                value=1.00,
                step=0.01,
                format="%.2f ct"
            )

            c_sub1, c_sub2 = st.columns(2, gap="medium")
            with c_sub1:
                cut = st.selectbox(
                    "Cut quality",
                    ["Ideal", "Premium", "Very Good", "Good", "Fair"]
                )
            with c_sub2:
                color = st.selectbox(
                    "Color grade",
                    ["D", "E", "F", "G", "H", "I", "J"]
                )

            clarity = st.selectbox(
                "Clarity grade",
                ["IF", "VVS1", "VVS2", "VS1", "VS2", "SI1", "SI2", "I1"]
            )

        # -------- RIGHT BENTO: 02 PHYSICAL MEASUREMENTS --------
        with right_bento:
            st.markdown('<div class="bento-kicker">02 · PHYSICAL MEASUREMENTS</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="bento-sub">Adjust proportions and dimensions (mm).</div>',
                unsafe_allow_html=True
            )

            p_sub1, p_sub2 = st.columns(2, gap="medium")
            with p_sub1:
                depth = st.slider(
                    "Total depth",
                    min_value=40.0,
                    max_value=80.0,
                    value=61.5,
                    step=0.1,
                    format="%.1f%%"
                )
            with p_sub2:
                table = st.slider(
                    "Table width",
                    min_value=40.0,
                    max_value=100.0,
                    value=56.0,
                    step=0.1,
                    format="%.1f%%"
                )

            d1, d2, d3 = st.columns(3, gap="small")
            with d1:
                x = st.slider(
                    "Length (X)",
                    min_value=0.1,
                    max_value=11.0,
                    value=6.5,
                    step=0.1,
                    format="%.1f mm"
                )
            with d2:
                y = st.slider(
                    "Width (Y)",
                    min_value=0.1,
                    max_value=11.0,
                    value=6.5,
                    step=0.1,
                    format="%.1f mm"
                )
            with d3:
                z = st.slider(
                    "Depth (Z)",
                    min_value=0.1,
                    max_value=7.0,
                    value=4.0,
                    step=0.1,
                    format="%.1f mm"
                )

        # -------- SUMMARY BAR + SUBMIT --------
        lw_ratio = (x / y) if y else 0.0
        st.markdown(
            '<div class="spec-strip">'
            f'<span class="spec-chip"><strong>{carat:.2f} ct</strong></span>'
            f'<span class="spec-chip">Cut: <strong>{cut}</strong></span>'
            f'<span class="spec-chip">Color: <strong>{color}</strong></span>'
            f'<span class="spec-chip">Clarity: <strong>{clarity}</strong></span>'
            f'<span class="spec-chip">Depth: <strong>{depth:.1f}%</strong></span>'
            f'<span class="spec-chip">Table: <strong>{table:.1f}%</strong></span>'
            f'<span class="spec-chip">L/W: <strong>{lw_ratio:.2f}</strong></span>'
            '</div>',
            unsafe_allow_html=True
        )

        submitted = st.form_submit_button(
            "DISCOVER MY DIAMOND'S VALUE  →",
            use_container_width=True
        )

    # -------- FORM SUBMISSION & PRICE PREDICTION --------
    if submitted:
        diamond_input = {
            "carat": carat,
            "cut": cut,
            "color": color,
            "clarity": clarity,
            "depth": depth,
            "table": table,
            "x": x,
            "y": y,
            "z": z
        }

        input_df = pd.DataFrame([diamond_input])
        st.session_state.diamond_input = diamond_input

        try:
            predicted_price = model.predict(input_df)[0]
            st.session_state.predicted_price = float(predicted_price)

            st.markdown("---")

            st.markdown(
                f'<div class="price-result-card">'
                f'<div class="price-result-label">YOUR DIAMOND\'S ESTIMATED VALUE</div>'
                f'<div class="price-result-value">${predicted_price:,.2f}</div>'
                f'<div class="price-result-sub">Estimated price generated by Random Forest Regression</div>'
                f'</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<h3 style="color: #292722; font-family: \'Playfair Display\', serif; '
                'font-weight: 400; margin-bottom: 12px;">Diamond Profile</h3>',
                unsafe_allow_html=True
            )

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Carat", f"{carat:.2f} ct")
            col2.metric("Cut", cut)
            col3.metric("Color", color)
            col4.metric("Clarity", clarity)

            col5, col6, col7, col8 = st.columns(4)
            col5.metric("Depth", f"{depth:.1f}%")
            col6.metric("Table", f"{table:.1f}%")
            col7.metric("Length", f"{x:.1f} mm")
            col8.metric("Width", f"{y:.1f} mm")

            st.markdown(
                f'<p style="color: #6E675F; font-size: 13px; margin-top: 10px; margin-bottom: 14px;">'
                f'Diamond dimensions: {x:.1f} × {y:.1f} × {z:.1f} mm</p>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div style="'
                'background: rgba(255, 255, 255, 0.72); '
                'border: 1px solid rgba(141, 119, 98, 0.30); '
                'border-radius: 14px; '
                'padding: 14px 18px; '
                'color: #51483F; '
                'font-family: \'DM Sans\', sans-serif; '
                'font-size: 13px; '
                'margin-bottom: 12px;">'
                'This is a machine-learning-based price estimate, '
                'not a certified professional diamond appraisal.'
                '</div>',
                unsafe_allow_html=True
            )

        except Exception as e:
            st.error("Unable to generate diamond price prediction.")
            st.exception(e)

    # -------- BACK TO HOME --------
    st.write("")

    if st.button("← Back to Home"):
        navigate("Home")


# ---------------- ABOUT PAGE ----------------
elif st.session_state.page == "About":

    st.markdown(
        '<div class="eyebrow">ABOUT DIAMOND IQ · OUR PROJECT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero-title" style="font-size:48px;">
            Where elegance meets<br>
            <em>intelligence.</em>
        </div>
        <div class="hero-description">
            DIAMOND IQ is a machine-learning-based diamond price estimation
            system that explores the relationship between diamond characteristics
            and their market value.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.markdown("<hr>", unsafe_allow_html=True)

    # PROJECT OVERVIEW
    st.markdown(
        '<div class="section-label">01 · PROJECT OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.write("")

    overview_left, overview_right = st.columns([1.2, 1], gap="large")

    with overview_left:
        st.markdown(
            """
            ### Understanding the value of a diamond

            Diamond pricing depends on several interconnected characteristics.
            Evaluating these characteristics manually can be complex.

            Our project uses machine learning to estimate diamond prices
            based on measurable attributes such as carat weight, cut,
            color, clarity, and physical dimensions.

            The goal is to create an intuitive interface that makes
            data-driven diamond valuation easier to explore.
            """
        )

    with overview_right:
        st.markdown(
            """
            <div class="glass-card" style="text-align:left;min-height:220px;">
                <div class="card-num">PROJECT IDENTITY</div>
                <h3 style="font-size:28px;">DIAMOND IQ</h3>
                <p class="card-sub">Diamond Price Estimation</p>
                <hr>
                <p style="font-size:13px;line-height:1.8;color:#6E675F;">
                    A machine learning project combining data analysis,
                    predictive modelling, and an interactive Streamlit
                    interface.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")
    st.markdown("<hr>", unsafe_allow_html=True)

    # PROBLEM STATEMENT
    st.markdown(
        '<div class="section-label">02 · THE PROBLEM</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        """
        ### Why diamond price estimation?

        The market value of a diamond varies significantly depending on
        its quality and physical characteristics. Traditional valuation
        methods may require expert knowledge and extensive market experience.

        DIAMOND IQ aims to simplify this process by using a trained
        machine learning regression model to estimate prices from
        diamond specifications.
        """
    )

    st.write("")
    st.markdown("<hr>", unsafe_allow_html=True)

    # TECHNOLOGY STACK
    st.markdown(
        '<div class="section-label">03 · TECHNOLOGY STACK</div>',
        unsafe_allow_html=True
    )

    st.write("")

    tech1, tech2, tech3, tech4 = st.columns(4, gap="medium")

    technologies = [
        ("01", "Python", "Core programming language"),
        ("02", "Pandas", "Data processing and analysis"),
        ("03", "Scikit-learn", "Machine learning modelling"),
        ("04", "Streamlit", "Interactive web application"),
    ]

    for col, (number, name, description) in zip(
        [tech1, tech2, tech3, tech4],
        technologies
    ):
        with col:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="card-num">{number}</div>
                    <h3>{name}</h3>
                    <p class="card-sub">{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    st.markdown("<hr>", unsafe_allow_html=True)

    # MACHINE LEARNING APPROACH
    st.markdown(
        '<div class="section-label">04 · MACHINE LEARNING APPROACH</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        """
        ### Random Forest Regression

        DIAMOND IQ uses the Random Forest Regression algorithm
        for diamond price estimation.

        Random Forest combines multiple decision trees to generate
        a prediction. It can capture complex relationships between
        diamond features and price.
        """
    )

    st.write("")

    step1, step2, step3 = st.columns(3, gap="medium")

    process = [
        ("01", "Input Features", "Diamond characteristics are entered."),
        ("02", "Model Processing", "The trained Random Forest model analyzes the inputs."),
        ("03", "Price Estimation", "The model produces an estimated diamond price."),
    ]

    for col, (number, title, description) in zip(
        [step1, step2, step3],
        process
    ):
        with col:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="card-num">{number}</div>
                    <h3>{title}</h3>
                    <p class="card-sub">{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    st.markdown("<hr>", unsafe_allow_html=True)

    # OBJECTIVES
    st.markdown(
        '<div class="section-label">05 · PROJECT OBJECTIVES</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        """
        - Develop a machine learning-based diamond price estimation system.
        - Analyze the relationship between diamond characteristics and price.
        - Apply Random Forest Regression for predictive modelling.
        - Build a clean and interactive user interface using Streamlit.
        - Make diamond price estimation accessible through a simple workflow.
        """
    )

    st.write("")
    st.markdown(
        '<div class="bottom-note">PRECISION · TRANSPARENCY · INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.write("")

    if st.button("← Back to Home", key="about_back_home"):
        navigate("Home")