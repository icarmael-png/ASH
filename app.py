
import streamlit as st

from ash.ai_engine import get_ai_response

# ==========================================
# ASH CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ASH | Your Helper",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION MEMORY
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================
# INTERFACE DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: #e6f1ff;
}

h1, h2, h3 {
    color: #55dfff;
}

.stChatMessage {
    background-color: #101f33;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("◈ ASH")

    st.caption("YOUR HELPER")

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("INTERFACE: ONLINE")
    st.info("RESPONSE ENGINE: CONNECTED")
    st.warning("VOICE: NOT CONNECTED")
    st.warning("VISION: NOT CONNECTED")

    st.divider()

    st.markdown("### SYSTEM INFORMATION")

    st.write("Version: 0.4.1")
    st.write("Core: Python")
    st.write("Platform: Streamlit")

    st.divider()

    if st.button("CLEAR CONVERSATION", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ==========================================
# MAIN DASHBOARD
# ==========================================

st.title("◈ ASH")

st.subheader("Your Helper")

st.write(
    "Welcome to ASH. Your helper is ready "
    "to receive your questions and commands."
)

st.divider()

# ==========================================
# CONVERSATION TERMINAL
# ==========================================

st.markdown("### ◈ CONVERSATION TERMINAL")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# ==========================================
# USER INPUT
# ==========================================

user_input = st.chat_input("Send a message to ASH...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):

        with st.spinner("ASH is processing..."):

            try:
                response = get_ai_response(
                    st.session_state.messages
                )

            except Exception:
                response = (
                    "ASH encountered a connection error. "
                    "Please try again."
                )

            st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption("ASH SYSTEM | YOUR HELPER | BUILD 0.4.1")
