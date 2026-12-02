
import streamlit as st

from ash.ai_engine import get_ai_response

# ==========================================
# ASH CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ASH | AI System",
    page_icon="◈",
    layout="wide"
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
    st.caption("INDEPENDENT AI RESEARCH SYSTEM")

    st.divider()

    st.markdown("### SYSTEM STATUS")
    st.success("INTERFACE: ONLINE")
    st.info("AI ENGINE: API INTEGRATION")
    st.warning("VOICE: NOT CONNECTED")
    st.warning("VISION: NOT CONNECTED")

    st.divider()

    st.markdown("### SYSTEM INFORMATION")
    st.write("Version: 0.3.0")
    st.write("Language: Python")
    st.write("AI: OpenAI API")

# ==========================================
# MAIN DASHBOARD
# ==========================================

st.title("◈ ASH")
st.subheader("Artificial Intelligence Research System")

st.write(
    "Welcome to ASH. Your experimental AI assistant "
    "is being connected to an external language model."
)

st.divider()

st.markdown("### ◈ CONVERSATION TERMINAL")

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Receive user input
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
                    "Please check the API configuration."
                )

            st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

st.divider()

st.caption("ASH AI SYSTEM | EXPERIMENTAL BUILD 0.3.0")
