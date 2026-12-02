
import streamlit as st

# ==========================================
# ASH - ARTIFICIAL INTELLIGENCE SYSTEM
# ==========================================

st.set_page_config(
    page_title="ASH | AI System",
    page_icon="◈",
    layout="wide"
)

# ==========================================
# INTERFACE
# ==========================================

st.title("◈ ASH")
st.subheader("Artificial Intelligence Research System")

st.markdown("""
Welcome to ASH.

ASH is an experimental AI project focused on
machine learning, computer vision, voice recognition,
and future robotics integration.
""")

st.divider()

st.header("SYSTEM STATUS")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("AI ENGINE: IN DEVELOPMENT")

with col2:
    st.info("VISION: NOT CONNECTED")

with col3:
    st.info("ROBOTICS: NOT CONNECTED")

st.divider()

st.header("CONVERSATION TERMINAL")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Send a message to ASH...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    response = (
        "Hello! I am ASH. My intelligence engine "
        "is currently under development."
    )

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

st.divider()

st.caption("ASH | EXPERIMENTAL BUILD 0.1.0")
