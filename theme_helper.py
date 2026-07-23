import streamlit as st


def apply_fintech_theme():
    st.markdown(
        """
        <style>
        :root {
            color-scheme: dark;
        }
        body, .stApp, [data-testid="stAppViewContainer"], .main .block-container, .reportview-container .main {
            background: radial-gradient(circle at top left, rgba(56, 189, 248, 0.12), transparent 34%),
                        radial-gradient(circle at bottom right, rgba(59, 130, 246, 0.16), transparent 34%),
                        linear-gradient(135deg, #020617 0%, #0b1220 45%, #111827 100%) !important;
            color: #e2e8f0 !important;
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f172a 0%, #111827 100%) !important;
            border-right: 1px solid rgba(255,255,255,0.08) !important;
            box-shadow: inset -2px 0 16px rgba(15, 23, 42, 0.35);
        }
        .stButton>button {
            background: linear-gradient(135deg, #06b6d4 0%, #7c3aed 100%) !important;
            color: #f8fafc !important;
            border: none !important;
            border-radius: 18px !important;
            padding: 0.85rem 1.6rem !important;
            font-weight: 700 !important;
            letter-spacing: 0.01em !important;
            box-shadow: 0 30px 60px rgba(99, 102, 241, 0.18) !important;
            transition: transform 0.28s ease, box-shadow 0.28s ease, filter 0.28s ease !important;
        }
        .stButton>button:hover {
            transform: translateY(-4px) !important;
            box-shadow: 0 32px 70px rgba(99, 102, 241, 0.28) !important;
            filter: brightness(1.08) !important;
        }
        .stButton>button:focus {
            outline: 2px solid rgba(56, 189, 248, 0.55) !important;
            outline-offset: 2px !important;
        }
        .stButton>button[disabled] {
            opacity: 0.65 !important;
            cursor: not-allowed !important;
        }
        [data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"], .stTextInput>div>input, .stNumberInput>div>input, .stFileUploader>div>button {
            background: rgba(15, 23, 42, 0.94) !important;
            color: #e2e8f0 !important;
            border: 1px solid rgba(148, 163, 184, 0.16) !important;
            border-radius: 16px !important;
            box-shadow: inset 0 0 0 1px rgba(148, 163, 184, 0.08) !important;
        }
        .stTextInput>div>input:focus, .stNumberInput>div>input:focus, [data-baseweb="textarea"] textarea:focus, [data-baseweb="input"] input:focus {
            border-color: rgba(56, 189, 248, 0.72) !important;
            box-shadow: 0 0 0 4px rgba(56, 189, 248, 0.12) !important;
        }
        .stMarkdown, .stText, .stTextInput, .stNumberInput, .css-10trblm, .css-1kyxreq {
            color: #e2e8f0 !important;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #f8fafc !important;
        }
        .stAlert {
            border-radius: 24px !important;
            background: rgba(15, 23, 42, 0.92) !important;
            border: 1px solid rgba(148, 163, 184, 0.18) !important;
            box-shadow: 0 24px 45px rgba(15, 23, 42, 0.18) !important;
        }
        [data-testid="stDataFrame"], .stDataFrameContainer {
            border-radius: 22px !important;
            overflow: hidden !important;
            border: 1px solid rgba(148, 163, 184, 0.12) !important;
            background: rgba(15, 23, 42, 0.82) !important;
            box-shadow: 0 20px 45px rgba(15, 23, 42, 0.18) !important;
        }
        .glass-panel {
            background: rgba(15, 23, 42, 0.72);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 28px;
            box-shadow: 0 30px 70px rgba(14, 23, 41, 0.34);
            backdrop-filter: blur(18px);
            padding: 1.6rem;
        }
        .hero {
            padding: 32px;
            border-radius: 28px;
            background: linear-gradient(135deg, rgba(56, 189, 248, 0.2), rgba(124, 58, 237, 0.18));
            border: 1px solid rgba(56, 189, 248, 0.18);
            box-shadow: 0 32px 90px rgba(15, 23, 42, 0.25);
            animation: drift 12s ease-in-out infinite;
        }
        .fintech-chip {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.75rem 1.2rem;
            background: rgba(14, 165, 233, 0.16);
            border: 1px solid rgba(56, 189, 248, 0.22);
            border-radius: 999px;
            color: #dbeafe;
            font-weight: 700;
        }
        .sparkline {
            display: inline-flex;
            gap: 0.4rem;
            align-items: center;
            padding: 0.75rem 1rem;
            background: rgba(99, 102, 241, 0.14);
            border-radius: 18px;
            color: #e0f2fe;
        }
        .animated-card {
            animation: float 8s ease-in-out infinite;
        }
        @keyframes drift {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-8px); }
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-6px); }
        }
        @keyframes pulse {
            0%, 100% { box-shadow: 0 0 0 0 rgba(14, 165, 233, 0.14); }
            50% { box-shadow: 0 0 0 20px rgba(14, 165, 233, 0.08); }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
