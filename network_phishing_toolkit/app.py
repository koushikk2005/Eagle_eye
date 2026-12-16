import streamlit as st

st.set_page_config(
    page_title="Eagle Eye | Security Intelligence",
    page_icon="🦅",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: "DM Sans", sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 82% -10%, rgba(32, 184, 207, 0.14), transparent 32rem),
            linear-gradient(135deg, #070d16 0%, #0a151f 52%, #071019 100%);
        color: #EDF5F7;
    }

    [data-testid="stSidebar"] {
        background:
            linear-gradient(180deg, rgba(12, 25, 36, 0.98), rgba(7, 16, 24, 0.98));
        border-right: 1px solid rgba(98, 186, 203, 0.12);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.25rem;
    }

    [data-testid="stMetric"], .security-card {
        background: linear-gradient(145deg, rgba(18, 38, 58, 0.96), rgba(12, 27, 43, 0.96));
        border: 1px solid rgba(123, 174, 210, 0.14);
        border-radius: 14px;
        padding: 16px;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.12);
    }

    [data-testid="stMetricLabel"] {
        color: #93A9BD;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-size: 0.72rem;
        font-weight: 700;
    }

    [data-testid="stMetricValue"] {
        color: #F4F8FC;
        font-family: "Manrope", sans-serif;
    }

    [data-testid="stVerticalBlock"] {
        gap: 0.85rem;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 1.25rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: #F1F7FC;
        font-family: "Manrope", sans-serif;
        letter-spacing: -0.025em;
    }

    h1 {
        font-size: 2.05rem;
        font-weight: 800;
    }

    .stCaption, [data-testid="stCaptionContainer"] {
        color: #91A5B8 !important;
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        border-radius: 9px;
        border: 1px solid rgba(90, 190, 255, 0.24);
        min-height: 42px;
        font-weight: 700;
    }

    .stButton > button[kind="primary"],
    [data-testid="stFormSubmitButton"] > button[kind="primary"] {
        background: linear-gradient(135deg, #168BC4, #38BDF8);
        color: #06111B;
        border: none;
        box-shadow: 0 8px 22px rgba(56, 189, 248, 0.18);
    }

    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stSelectbox"] > div > div,
    [data-testid="stFileUploader"] {
        background: rgba(10, 24, 38, 0.92);
        border-color: rgba(133, 179, 211, 0.18);
        border-radius: 10px;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid rgba(133, 179, 211, 0.12);
        border-radius: 12px;
        overflow: hidden;
    }

    [data-testid="stAlert"] {
        border-radius: 11px;
        border-width: 1px;
    }

    .eagle-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        margin: 0 0 18px 2px;
    }

    .eagle-mark {
        width: 42px;
        height: 42px;
        display: grid;
        place-items: center;
        flex: 0 0 42px;
        border-radius: 12px;
        background: linear-gradient(145deg, #1B9DD3, #7DD3FC);
        color: #071521;
        font-size: 21px;
        box-shadow: 0 10px 24px rgba(56, 189, 248, 0.16);
    }

    .eagle-name {
        color: #F4F8FC;
        font-family: "Manrope", sans-serif;
        font-size: 1.12rem;
        font-weight: 800;
        letter-spacing: 0.02em;
        line-height: 1.05;
    }

    .eagle-tagline {
        color: #7E9AAF;
        font-size: 0.68rem;
        text-transform: uppercase;
        letter-spacing: 0.16em;
        margin-top: 5px;
    }

    .eyebrow {
        color: #55C4F5;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        margin-bottom: 5px;
    }

    .dashboard-hero {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        gap: 20px;
        min-height: 108px;
        margin: 2px 0 18px;
        padding: 22px 24px;
        border: 1px solid rgba(115, 181, 220, 0.14);
        border-radius: 16px;
        background:
            linear-gradient(105deg, rgba(18, 49, 73, 0.96), rgba(11, 29, 46, 0.70)),
            radial-gradient(circle at right, rgba(56, 189, 248, 0.12), transparent 16rem);
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.10);
    }

    .dashboard-hero h1 {
        margin: 0;
        font-size: 2.15rem;
    }

    .hero-status {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        color: #A9BBC9;
        font-size: 0.78rem;
        white-space: nowrap;
        padding-bottom: 8px;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #36D399;
        box-shadow: 0 0 12px rgba(54, 211, 153, 0.65);
    }

    @media (max-width: 760px) {
        .dashboard-hero {
            align-items: flex-start;
            flex-direction: column;
        }
        .hero-status { padding-bottom: 0; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown(
    """
    <div class="eagle-brand">
        <div class="eagle-mark">EE</div>
        <div>
            <div class="eagle-name">EAGLE EYE</div>
            <div class="eagle-tagline">Security Intelligence</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

navigation = st.navigation(
    [
        st.Page("pages/dashboard.py", title="Dashboard", default=True),
        st.Page("pages/traffic_analysis.py", title="Network Traffic Analysis"),
        st.Page("pages/http_https.py", title="HTTP vs HTTPS Analysis"),
        st.Page("pages/phishing_analyzer.py", title="Phishing Message Analyzer"),
        st.Page("pages/awareness_training.py", title="Phishing Awareness Training"),
        st.Page("pages/recommendations.py", title="Security Recommendations"),
        st.Page("pages/project_report.py", title="Project Report and Evidence"),
    ]
)
navigation.run()
