
import streamlit as st

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="TRUTHSCAN | Digital Verification",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background-color: #111c30;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #55b9ff;
    letter-spacing: 2px;
}

.subtitle {
    color: #a8b6cc;
    font-size: 16px;
}

.section-title {
    color: #55b9ff;
    font-size: 22px;
    font-weight: bold;
}

div[data-testid="stMetric"] {
    background-color: #17243a;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263b59;
}

.stButton > button {
    background-color: #1677d2;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #2495f5;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SIDEBAR
# ----------------------------------

with st.sidebar:

    st.markdown("## 🔎 TRUTHSCAN")

    st.caption("Digital Content Forensics")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "News Analysis",
            "Image Analysis",
            "Claim Verification",
            "Analysis History",
            "About Project"
        ]
    )

    st.divider()

    st.caption("AI-Powered Verification Platform")

    st.caption("Version 1.0")

# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">TRUTHSCAN</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'AI-Powered Digital Content Forensics & Verification Platform'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        '<div class="section-title">Verification Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Analyses", "0")

    with col2:
        st.metric("News Analysed", "0")

    with col3:
        st.metric("Images Analysed", "0")

    st.divider()

    st.markdown(
        '<div class="section-title">Choose Analysis Type</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📰 News Analysis")
        st.write(
            "Analyse news articles and text to identify "
            "potential misinformation indicators."
        )

        if st.button("Open News Analysis"):
            st.session_state["page"] = "News Analysis"
            st.rerun()

    with col2:
        st.markdown("### 🖼️ Image Analysis")
        st.write(
            "Upload an image and inspect its metadata "
            "and potential manipulation indicators."
        )

        if st.button("Open Image Analysis"):
            st.session_state["page"] = "Image Analysis"
            st.rerun()

    st.divider()

    st.markdown(
        '<div class="section-title">How TRUTHSCAN Works</div>',
        unsafe_allow_html=True
    )

    st.write("""
    1. Submit digital content for analysis.
    2. Analyse text or image characteristics.
    3. Verify claims using available evidence.
    4. Generate an explainable verification report.
    """)

# ----------------------------------
# NEWS ANALYSIS
# ----------------------------------

elif page == "News Analysis":

    st.title("📰 News Analysis")

    st.write(
        "Submit a news article or social media text "
        "for misinformation analysis."
    )

    news_text = st.text_area(
        "Enter news content",
        placeholder="Paste your news article here...",
        height=200
    )

    if st.button("Analyse News"):

        if news_text.strip():

            st.info(
                "News analysis module is not connected yet. "
                "We will implement the NLP detection engine next."
            )

        else:

            st.warning("Please enter some news content.")

# ----------------------------------
# IMAGE ANALYSIS
# ----------------------------------

elif page == "Image Analysis":

    st.title("🖼️ Image Analysis")

    st.write(
        "Upload an image for digital forensic inspection."
    )

    uploaded_image = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_image:

        st.image(
            uploaded_image,
            caption="Uploaded Image",
            use_container_width=True
        )

        st.info(
            "Image forensic analysis engine will be "
            "connected in the next development phase."
        )

# ----------------------------------
# CLAIM VERIFICATION
# ----------------------------------

elif page == "Claim Verification":

    st.title("🔍 Claim Verification")

    claim = st.text_area(
        "Enter a claim to verify",
        placeholder="Enter a statement or claim..."
    )

    if st.button("Verify Claim"):

        if claim.strip():

            st.info(
                "Claim verification engine is coming in "
                "the next development phase."
            )

        else:

            st.warning("Please enter a claim.")

# ----------------------------------
# ANALYSIS HISTORY
# ----------------------------------

elif page == "Analysis History":

    st.title("📋 Analysis History")

    st.info(
        "No analysis records available yet. "
        "History functionality will be implemented later."
    )

# ----------------------------------
# ABOUT PROJECT
# ----------------------------------

elif page == "About Project":

    st.title("About TRUTHSCAN")

    st.write("""
    TRUTHSCAN is an AI-powered digital content
    forensics and verification platform.

    Its objective is to help users investigate:

    - Potentially misleading news.
    - Suspicious image modifications.
    - Unverified digital claims.
    - Supporting evidence and source credibility.

    **Technologies:**

    - Python
    - Machine Learning
    - Natural Language Processing
    - OpenCV
    - Streamlit
    - SQLite
    """)

    st.success(
        "Our mission: Make digital information "
        "verification more accessible and transparent."
    )

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "TRUTHSCAN | AI-Powered Digital Content Forensics | "
    "Built with Python"
)
