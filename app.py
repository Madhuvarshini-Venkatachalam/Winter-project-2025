import streamlit as st
from PIL import Image
import time


# ======================== PAGE CONFIG ===========================
st.set_page_config(
    page_title="MelodyAI – AI Music Generator",
    page_icon="🎵",
    layout="wide"
)


# ======================== GLOBAL CSS ===========================
st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(90deg, rgba(30,0,60,0.9), rgba(120,0,140,0.8)), 
                    url('hero.png');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: white !important;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .hero-title {
        font-size: 80px;
        font-weight: 900;
        line-height: 1.0;
        margin-top: 80px;
        background: -webkit-linear-gradient(#ff40c8, #ff6af0);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-sub {
        font-size: 26px;
        opacity: 0.92;
        max-width: 800px;
    }

    .big-btn {
        background: #ff40c8;
        padding: 16px 40px;
        border-radius: 40px;
        border: none;
        font-size: 20px;
        font-weight: 700;
        cursor: pointer;
        transition: 0.3s;
    }
    .big-btn:hover {
        background: #ff1290;
        transform: scale(1.05);
    }

    .outline-btn {
        padding: 14px 40px;
        border: 2px solid white;
        background: transparent;
        border-radius: 40px;
        font-size: 20px;
        cursor: pointer;
        transition: 0.3s;
        color: white;
        font-weight: 600;
    }
    .outline-btn:hover {
        background: white;
        color: black;
        transform: scale(1.05);
    }

    .section-card {
        background: rgba(255,255,255,0.08);
        padding: 30px;
        border-radius: 18px;
        margin-top: 40px;
        backdrop-filter: blur(10px);
    }

    </style>
""", unsafe_allow_html=True)



# ======================== HERO SECTION ===========================
st.markdown("<br><br><br>", unsafe_allow_html=True)

left, right = st.columns([1.3, 1])

with left:
    st.markdown('<div class="hero-title">AI MUSIC<br>GENERATOR</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-sub">Create royalty-free music in seconds using cutting-edge neural audio synthesis.</div>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns([0.33, 0.4])
    with c1:
        st.markdown('<button class="big-btn" onclick="window.location.href=\'#composer\'">Start For Free</button>', unsafe_allow_html=True)
    with c2:
        st.markdown('<button class="outline-btn" onclick="window.location.href=\'#pricing\'">Pricing</button>', unsafe_allow_html=True)

with right:
    try:
        img = Image.open("hero.png")
        st.image(img, use_column_width=True)
    except:
        st.warning("⚠ Could not load hero.png — check file name or location.")

st.markdown("<br><br><br>", unsafe_allow_html=True)



# ======================== COMPOSER SECTION ===========================
st.markdown("<h1 id='composer'>🎵 Create Your Track</h1>", unsafe_allow_html=True)
st.markdown("Describe a melody and choose an instrument. (Demo mode — AI disabled.)")

st.markdown('<div class="section-card">', unsafe_allow_html=True)

melody = st.text_area("Describe your melody:", placeholder="Example: Ambient synth pads with deep bass...")
instrument = st.selectbox("Instrument:", ["Piano", "Guitar", "Synth Lead", "EDM Bass", "Pad", "Drums"])

if st.button("Compose Now 🎶"):
    with st.spinner("AI composing your track…"):
        time.sleep(2)
    st.success("Demo complete! (AI generation disabled here.)")

st.markdown('</div>', unsafe_allow_html=True)



# ======================== PRICING SECTION ===========================
st.markdown("<br><h1 id='pricing'>💎 Pricing</h1>", unsafe_allow_html=True)

colA, colB, colC = st.columns(3)

with colA:
    st.markdown("""<div class='section-card'>
        <h2>Free</h2>
        <ul>
            <li>5 tracks / month</li>
            <li>Basic instruments</li>
            <li>MP3 export</li>
        </ul>
    </div>""", unsafe_allow_html=True)

with colB:
    st.markdown("""<div class='section-card'>
        <h2>Pro</h2>
        <ul>
            <li>Unlimited tracks</li>
            <li>Premium instruments</li>
            <li>High-quality WAV</li>
        </ul>
    </div>""", unsafe_allow_html=True)

with colC:
    st.markdown("""<div class='section-card'>
        <h2>Studio</h2>
        <ul>
            <li>Commercial license</li>
            <li>Mastering tools</li>
            <li>Studio quality</li>
        </ul>
    </div>""", unsafe_allow_html=True)

