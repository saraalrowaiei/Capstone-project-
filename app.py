import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import joblib
import math
import base64
from pathlib import Path
from html import escape
from features import extract_features, NORMALIZATION_VERSION


# Page configuration
st.set_page_config(
    page_title="PhishGuard",
    page_icon="🛡️",
    layout="centered"
)


# Load the website background image
background_path = (
    Path(__file__).resolve().parent /
    "phishguard_phishing_background.jpg"
)

if background_path.exists():
    background_image = base64.b64encode(
        background_path.read_bytes()
    ).decode()
    background_style = f'url("data:image/jpeg;base64,{background_image}")'
else:
    background_style = "none"


# Website design
website_css = """
<style>
.stApp {
    background-color: #061719;
    background-image:
        linear-gradient(
            180deg,
            rgba(3, 14, 20, 0.12),
            rgba(3, 14, 20, 0.58) 55%,
            rgba(6, 23, 25, 0.93) 100%
        ),
        BACKGROUND_IMAGE;
    background-size: cover;
    background-position: center top;
    background-attachment: fixed;
    color: #f1f5f9;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #f1f5f9;
}

[data-testid="stWidgetLabel"] p {
    color: #b9c8da !important;
}

[data-testid="stTextInput"] input {
    background: #080f1e;
    color: #ffffff;
}

[data-testid="stTextInput"] input::placeholder {
    color: #94a3b8;
    opacity: 1;
}

[data-baseweb="input"] {
    background: #080f1e !important;
    border: 1px solid #34465b;
    border-radius: 10px;
}

[data-testid="stForm"] {
    background: #111d30;
    border: 1px solid #2b4058;
    border-radius: 16px;
}

.stFormSubmitButton button {
    background: #087fb2;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: bold;
}

.stFormSubmitButton button:hover {
    background: #069ace;
    color: white;
}

.brand {
    display: flex;
    align-items: center;
    gap: 15px;
}

.brand-icon {
    background: linear-gradient(145deg, #15c9bc, #08778c);
    border-radius: 12px;
    width: 50px;
    height: 50px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
    box-shadow: 0 0 24px rgba(25, 219, 188, 0.22);
}

.brand-name {
    font-size: 30px;
    font-weight: bold;
    letter-spacing: -0.8px;
    color: #f1f5f9;
}

.subtitle {
    color: #9cc4c7;
    font-size: 15px;
}

[data-testid="stMarkdownContainer"] hr {
    border-color: rgba(74, 166, 154, 0.35);
}

.hero {
    text-align: center;
    padding: 35px 0 25px;
}

.hero h1 {
    font-size: clamp(28px, 5vw, 44px);
    font-weight: bold;
    letter-spacing: -1.3px;
    margin-bottom: 10px;
    color: #f3f9fb;
    text-shadow: 0 4px 18px rgba(0, 0, 0, 0.6);
}

.hero h1 span {
    color: #47e2cb;
}

.hero p {
    color: #d0e5e6;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.8);
}

.footer {
    text-align: center;
    color: #b1c8cc;
    font-size: 12px;
    padding: 20px;
    line-height: 1.5;
}
</style>
"""

st.markdown(
    website_css.replace("BACKGROUND_IMAGE", background_style),
    unsafe_allow_html=True
)


# Load the trained model
model_path = (
    Path(__file__).resolve().parent /
    "models" /
    "phishing_model_submission.pkl"
)

if not model_path.exists():
    st.error("Updated model not found.")
    st.stop()


@st.cache_resource
def load_model(path, modified_time):
    return joblib.load(path)


saved_model = load_model(
    str(model_path),
    model_path.stat().st_mtime_ns
)

if saved_model.get("normalization_version") != NORMALIZATION_VERSION:
    st.error("Model and feature extraction versions do not match.")
    st.stop()

model = saved_model["model"]
threshold = saved_model["threshold"]
feature_names = saved_model["features"]


# Website header
st.markdown(
    '<div class="brand">'
    '<div class="brand-icon">🛡️</div>'
    '<div>'
    '<div class="brand-name">PhishGuard</div>'
    '<div class="subtitle">Intelligent URL Detection</div>'
    '</div></div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    '<div class="hero">'
    '<h1>Think Before You <span>Click.</span></h1>'
    '<p>Analyze suspicious URLs using machine learning.</p>'
    '</div>',
    unsafe_allow_html=True
)


# URL scanner
with st.form("url_scanner"):

    st.markdown("### 🔗 URL Scanner")

    url = st.text_input(
        "Enter a website URL",
        placeholder="https://www.example.com"
    )

    analyze = st.form_submit_button(
        "Analyze URL",
        use_container_width=True
    )


# Analyze the URL
if analyze:

    try:
        features = extract_features(url)

        input_data = pd.DataFrame([features])
        input_data = input_data[feature_names]

        if saved_model["score_method"] == "predict_proba":

            probability = model.predict_proba(input_data)[0][1]

        else:

            value = model.decision_function(input_data)[0]

            probability = 1 / (
                1 + np.exp(-np.clip(value, -60, 60))
            )

        score = float(probability * 100)


        # Prediction result
        if probability >= threshold:

            result = "Potential Phishing Detected"
            color = "#fb7185"
            background = "#301d28"
            border = "#854454"
            symbol = "⚠️"

            recommendation = (
                "Avoid opening the link or entering personal "
                "information. Verify the URL through an official source."
            )

        else:

            result = "Likely Legitimate"
            color = "#4ade80"
            background = "#102d29"
            border = "#285e52"
            symbol = "🛡️"

            recommendation = (
                "The model did not flag this URL. Always verify "
                "links before entering sensitive information."
            )


        # Calculate the threshold marker
        angle = math.pi * (1 - threshold)

        x1 = 150 + 108 * math.cos(angle)
        y1 = 145 - 108 * math.sin(angle)

        x2 = 150 + 130 * math.cos(angle)
        y2 = 145 - 130 * math.sin(angle)


        # Display result card and phishing score gauge
        result_html = f"""
        <html>
        <body style="
            margin:0;
            font-family:Arial,sans-serif;
            background:transparent;
        ">

        <div style="
            background:{background};
            border:1px solid {border};
            border-radius:18px;
            padding:22px;
            text-align:center;
            color:{color};
        ">

            <h2>{symbol} {result}</h2>

            <svg viewBox="0 0 300 175"
                 style="width:100%;max-width:330px;">

                <path
                    d="M30 145 A120 120 0 0 1 270 145"
                    fill="none"
                    stroke="#34465b"
                    stroke-width="16"
                    stroke-linecap="round"
                />

                <path
                    d="M30 145 A120 120 0 0 1 270 145"
                    fill="none"
                    stroke="{color}"
                    stroke-width="16"
                    stroke-linecap="round"
                    pathLength="100"
                    stroke-dasharray="{score} 100"
                />

                <line
                    x1="{x1}" y1="{y1}"
                    x2="{x2}" y2="{y2}"
                    stroke="white"
                    stroke-width="3"
                />

                <text
                    x="150" y="110"
                    text-anchor="middle"
                    fill="{color}"
                    font-size="36"
                    font-weight="bold">
                    {score:.2f}%
                </text>

                <text
                    x="150" y="132"
                    text-anchor="middle"
                    fill="#b9c8da"
                    font-size="12">
                    PHISHING SCORE
                </text>

                <text
                    x="150" y="170"
                    text-anchor="middle"
                    fill="#b9c8da"
                    font-size="11">
                    Decision threshold: {threshold:.0%}
                </text>

            </svg>

            <p style="
                color:#b9c8da;
                font-size:13px;
                overflow-wrap:anywhere;
                max-height:55px;
                overflow:auto;">
                {escape(url)}
            </p>

            <div style="
                background:#111d30;
                padding:16px;
                border-radius:12px;
                text-align:left;
                color:#edf4fc;
                line-height:1.5;">

                <strong>Security Recommendation</strong>

                <p style="color:#b9c8da;margin-bottom:0;">
                    {recommendation}
                </p>

            </div>

        </div>

        </body>
        </html>
        """

        components.html(
            result_html,
            height=500,
            scrolling=False
        )

    except ValueError:

        st.warning(
            "Please enter a valid URL starting with "
            "http:// or https://."
        )

    except Exception:

        st.error(
            "Unable to analyze the URL. "
            "Please check the model configuration."
        )


# Footer
st.markdown(
    '<div class="footer">'
    'Predictions are advisory and do not guarantee website safety.'
    '</div>',
    unsafe_allow_html=True
)