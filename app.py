import streamlit as st

st.set_page_config(
    page_title="Library Intelligence Platform",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* Background */

.stApp{
    background: linear-gradient(
        -45deg,
        #0f172a,
        #1e3a8a,
        #7c3aed,
        #0f172a
    );
    background-size:400% 400%;
    animation:gradient 15s ease infinite;
}

@keyframes gradient{
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}

/* Sidebar */

section[data-testid="stSidebar"]{
    background: rgba(15,23,42,0.9);
}

/* Hero */

.hero{
    text-align:center;
    padding:50px;
    border-radius:25px;
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(12px);
    color:white;
    animation:float 4s ease-in-out infinite;
}

@keyframes float{
    0%{transform:translateY(0);}
    50%{transform:translateY(-8px);}
    100%{transform:translateY(0);}
}

/* Feature Cards */

.card{
    background:rgba(255,255,255,0.10);
    backdrop-filter:blur(10px);
    border-radius:20px;
    padding:25px;
    text-align:center;
    color:white;
    transition:0.4s;
    min-height:220px;
}

.card:hover{
    transform:translateY(-10px);
    box-shadow:0px 20px 40px rgba(0,0,0,0.3);
}

/* Text */

h1,h2,h3,h4,p{
    color:white !important;
}

/* Button */

.stButton>button{
    width:100%;
    background:linear-gradient(
        135deg,
        #3b82f6,
        #8b5cf6
    );
    color:white;
    border:none;
    border-radius:12px;
    font-weight:bold;
}

/* Metric */

div[data-testid="stMetric"]{
    background:rgba(255,255,255,0.1);
    border-radius:15px;
    padding:10px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">

<h1>📚 AI Library Intelligence Platform</h1>

<h3>
OCR Powered • Smart Inventory • Employee Analytics
</h3>

<p>
Convert handwritten library registers into intelligent digital records automatically.
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    <h2>🤖 OCR Automation</h2>
    <p>
    Scan registers and automatically detect books,
    borrowers and dates.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h2>📚 Smart Inventory</h2>
    <p>
    Auto-create books and update circulation
    status in real time.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h2>👨‍💼 Employee Tracking</h2>
    <p>
    Link every circulation entry with employee
    records automatically.
    </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Books", "500+")

with c2:
    st.metric("Employees", "100+")

with c3:
    st.metric("OCR Accuracy", "95%")

with c4:
    st.metric("Automation", "24/7")

st.markdown("<br>", unsafe_allow_html=True)

st.success(
    "🚀 Navigate using the sidebar to access Books, Employees, OCR Upload, Transactions, Reports and Analytics."
)