
import streamlit as st
import joblib

from pathlib import Path
from ash.trainer import train_ash
from ash.responses import generate_response

# ==========================================
# ASH CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent
MODEL_FILE = ROOT / "models" / "ash_brain.joblib"

st.set_page_config(
    page_title="ASH | AI System",
    page_icon="◈",
    layout="wide"
)

# ==========================================
# LOAD ASH INTELLIGENCE
# ==========================================

@st.cache_resource
def load_ash_model():

    if not MODEL_FILE.exists():
        train_ash()

    return joblib.load(MODEL_FILE)


try:
    model = load_ash_model()
    model_status = True

except Exception as error:
    model = None
    model_status = False
    st.error(f"ASH model error: {error}")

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

    if model_status:
        st.success("AI ENGINE: ONLINE")
        st.success("MODEL: TRAINED")
    else:
        st.error("AI ENGINE: OFFLINE")

    st.divider()

    st.markdown("### SYSTEM INFORMATION")
    st.write("Version: 0.2.0")
    st.write("Language: Python")
    st.write("Framework: Streamlit")
    st.write("Model: TF-IDF + Logistic Regression")

# ==========================================
# MAIN DASHBOARD
# ==========================================

st.title("ASH ◈")
st.subheader("Artificial Intelligence Research Interface")

st.write(
    "Welcome to ASH. Its first machine-learning "
    "model is now connected to the conversation terminal."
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

    if model_status:
        intent = model.predict([user_input])[0]
        response = generate_response(intent)
    else:
        response = (
            "My machine-learning engine is currently offline."
        )

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

st.divider()

st.caption("ASH AI SYSTEM | EXPERIMENTAL BUILD 0.2.0")
