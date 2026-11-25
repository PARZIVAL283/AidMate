
import streamlit as st
from dotenv import load_dotenv
from utils.ai import get_first_aid_guidance

load_dotenv()

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AidMate | First Aid Assistant",
    page_icon="🚑",
    layout="centered"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .block-container {
        max-width: 850px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .hero {
        text-align: center;
        padding: 25px 15px 20px;
    }

    .hero-icon {
        font-size: 55px;
        margin-bottom: 5px;
    }

    .hero h1 {
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 5px;
        color: #E63946;
    }

    .hero p {
        font-size: 16px;
        color: #888;
    }

    .emergency-banner {
        background: rgba(230, 57, 70, 0.10);
        border: 1px solid rgba(230, 57, 70, 0.35);
        padding: 14px 18px;
        border-radius: 12px;
        margin: 15px 0 25px;
        text-align: center;
        color: inherit;
    }

    .section-title {
        font-size: 21px;
        font-weight: 700;
        margin: 25px 0 12px;
    }

    .stButton button {
        border-radius: 12px;
        min-height: 48px;
        font-weight: 600;
        transition: 0.2s;
    }

    .stTextArea textarea {
        border-radius: 12px;
    }

    .result-box {
        padding: 20px;
        border-radius: 14px;
        border: 1px solid rgba(128,128,128,0.25);
        margin-top: 15px;
    }

    .footer {
        text-align: center;
        color: #888;
        font-size: 12px;
        padding-top: 25px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "description" not in st.session_state:
    st.session_state.description = ""

if "guidance" not in st.session_state:
    st.session_state.guidance = None

if "urgency" not in st.session_state:
    st.session_state.urgency = None


# ==========================================
# HERO
# ==========================================

st.markdown("""
<div class="hero">
    <div class="hero-icon">🚑</div>
    <h1>AidMate</h1>
    <p>Your AI-powered first-aid companion</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# EMERGENCY NOTICE
# ==========================================

st.markdown("""
<div class="emergency-banner">
    🚨 <b>Life-threatening emergency?</b><br>
    Contact your local emergency services immediately.
</div>
""", unsafe_allow_html=True)


# ==========================================
# COMMON SITUATIONS
# ==========================================

st.markdown('<div class="section-title">What happened?</div>',
            unsafe_allow_html=True)

st.caption("Select a situation to get started, or describe it below.")

cases = [
    ("🩸", "Cuts & Bleeding"),
    ("🔥", "Burns"),
    ("🫁", "Choking"),
    ("😵", "Fainting"),
    ("🤧", "Allergic Reaction"),
    ("🧠", "Head Injury"),
    ("☠️", "Poisoning"),
    ("⚡", "Seizure"),
]

case_descriptions = {
    "Cuts & Bleeding": "Minor cut or bleeding",
    "Burns": "Minor burn",
    "Choking": "Choking",
    "Fainting": "Fainting",
    "Allergic Reaction": "Allergic reaction",
    "Head Injury": "Head injury",
    "Poisoning": "Poisoning",
    "Seizure": "Seizure",
}

cols = st.columns(4)

for index, (emoji, case) in enumerate(cases):
    with cols[index % 4]:
        if st.button(
            f"{emoji}\n{case}",
            key=f"case_{index}",
            use_container_width=True
        ):
            st.session_state.description = case_descriptions[case]
            st.session_state.guidance = None
            st.rerun()


# ==========================================
# DESCRIPTION INPUT
# ==========================================

st.markdown('<div class="section-title">Describe the situation</div>',
            unsafe_allow_html=True)

description = st.text_area(
    "Situation",
    value=st.session_state.description,
    placeholder=(
        "Example: My friend accidentally cut their hand "
        "while cooking. The wound is bleeding slightly..."
    ),
    height=120,
    label_visibility="collapsed"
)

st.session_state.description = description


# ==========================================
# GENERATE GUIDANCE
# ==========================================

if st.button(
    "🚑 Get First-Aid Guidance",
    type="primary",
    use_container_width=True
):

    if not description.strip():
        st.warning("Please select a situation or describe what happened.")

    else:
        with st.spinner("AidMate is preparing your guidance..."):

            try:
                guidance = get_first_aid_guidance(description)

                if not guidance or not guidance.strip():
                    raise ValueError("Empty AI response")

                upper_guidance = guidance.upper()

                if "URGENCY: EMERGENCY" in upper_guidance:
                    urgency = "EMERGENCY"
                elif "URGENCY: URGENT" in upper_guidance:
                    urgency = "URGENT"
                else:
                    urgency = "GENERAL"

                st.session_state.guidance = guidance
                st.session_state.urgency = urgency

            except Exception:
                st.error(
                    "Something went wrong. Please try again later."
                )


# ==========================================
# RESULTS
# ==========================================

if st.session_state.guidance:

    st.divider()

    st.markdown("### 📋 Your First-Aid Guidance")

    urgency = st.session_state.urgency
    guidance = st.session_state.guidance

    if urgency == "EMERGENCY":
        st.error(
            "🚨 POSSIBLE EMERGENCY — Contact emergency services immediately."
        )

    elif urgency == "URGENT":
        st.warning(
            "⚠️ URGENT — Seek prompt professional medical assessment."
        )

    else:
        st.success("✅ GENERAL FIRST-AID GUIDANCE")

    for label in [
        "URGENCY: EMERGENCY",
        "URGENCY: URGENT",
        "URGENCY: GENERAL"
    ]:
        guidance = guidance.replace(label, "")

    st.markdown(
        f'<div class="result-box">{guidance}</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "AidMate provides educational information only and "
        "does not replace professional medical care."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    Made with ❤️ for safer communities · AidMate
</div>
""", unsafe_allow_html=True)
