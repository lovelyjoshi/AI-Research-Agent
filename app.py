import streamlit as st
from pipeline import run_research_pipeline


# =====================================================
# PAGE SETTINGS
# =====================================================

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🤖",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(124, 58, 237, 0.25),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 90%,
            rgba(6, 182, 212, 0.18),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #080b18,
            #111827,
            #0f172a
        );
}

.block-container {
    max-width: 1000px;
    padding-top: 45px;
    padding-bottom: 50px;
}


/* Title */

h1 {
    text-align: center;
    font-size: 48px !important;
    font-weight: 800 !important;

    background: linear-gradient(
        90deg,
        #a78bfa,
        #818cf8,
        #22d3ee
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}


/* Subtitle */

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 19px;
    margin-top: -10px;
    margin-bottom: 5px;
}


/* Tagline */

.tagline {
    text-align: center;
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 35px;
}


/* Input */

.stTextInput label {
    color: #e2e8f0 !important;
    font-weight: 700 !important;
}

.stTextInput input {
    background-color: #111827 !important;
    color: white !important;

    border: 1px solid #475569 !important;
    border-radius: 12px !important;

    padding: 14px !important;
    font-size: 16px !important;
}

.stTextInput input:focus {
    border-color: #8b5cf6 !important;

    box-shadow:
        0 0 0 2px rgba(139, 92, 246, 0.20) !important;
}


/* Generate button */

.stButton > button {
    width: 100%;
    height: 52px;

    border: none;
    border-radius: 13px;

    color: white;
    font-size: 17px;
    font-weight: 700;

    background: linear-gradient(
        90deg,
        #7c3aed,
        #6366f1,
        #0891b2
    );

    transition: 0.25s;
}

.stButton > button:hover {
    transform: translateY(-2px);

    box-shadow:
        0 10px 30px rgba(99, 102, 241, 0.40);
}


/* Report heading */

.report-heading {
    color: #e9d5ff;
    font-size: 28px;
    font-weight: 800;
    margin-top: 30px;
}


/* Download */

.stDownloadButton > button {
    width: 100%;
    height: 45px;

    background: #1e293b;
    color: white;

    border: 1px solid #475569;
    border-radius: 12px;
}

.stDownloadButton > button:hover {
    border-color: #8b5cf6;
}


/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HEADER
# =====================================================

st.title("🤖 AI Research Agent")

st.markdown(
    '<p class="subtitle">Your intelligent research assistant</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="tagline">✦ Search • Analyze • Generate ✦</p>',
    unsafe_allow_html=True
)


# =====================================================
# INFORMATION
# =====================================================

st.subheader("🔎 What would you like to research?")

st.info(
    "Enter any topic and let the AI Research Agent "
    "search, analyze and generate a detailed research report."
)


# =====================================================
# TOPIC INPUT
# =====================================================

topic = st.text_input(
    "Research Topic",
    placeholder="e.g. Future of Artificial Intelligence"
)


# =====================================================
# GENERATE REPORT
# =====================================================

if st.button("🚀 Generate Research Report"):

    if topic.strip():

        # ---------------------------------------------
        # AI PROCESS
        # ---------------------------------------------

        with st.status(
            "🤖 AI agents are working...",
            expanded=True
        ) as status:

            st.write("🔎 Searching for relevant information...")

            st.write("🧠 Analyzing collected information...")

            st.write("📝 Generating research report...")

            result = run_research_pipeline(topic)

            status.update(
                label="✅ Research completed!",
                state="complete",
                expanded=False
            )


        # ---------------------------------------------
        # SUCCESS
        # ---------------------------------------------

        st.success("🎉 Research completed successfully!")


        # ---------------------------------------------
        # FINAL REPORT
        # ---------------------------------------------

        st.markdown(
            '<p class="report-heading">📄 Final Research Report</p>',
            unsafe_allow_html=True
        )

        st.divider()

        st.write(result["report"])


        # ---------------------------------------------
        # DOWNLOAD
        # ---------------------------------------------

        st.download_button(
            label="📥 Download Research Report",
            data=result["report"],
            file_name="research_report.txt",
            mime="text/plain"
        )


        # ---------------------------------------------
        # FEEDBACK
        # ---------------------------------------------

        st.divider()

        with st.expander("💬 View Agent Feedback"):

            st.write(result["feedback"])


    else:

        st.warning(
            "⚠️ Please enter a research topic first."
        )


# =====================================================
# FOOTER
# =====================================================

st.markdown(
    '<p class="footer">'
    'Powered by AI • Smart Research • Intelligent Analysis'
    '</p>',
    unsafe_allow_html=True
)