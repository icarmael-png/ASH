
import streamlit as st
from openai import OpenAI


def get_ai_response(messages):

    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except Exception:
        latest_message = messages[-1]["content"]

        return (
            "Hello! I'm ASH. My offline mode is active. "
            "I received your message: " + latest_message
        )

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model="gpt-6.2-sol",
        instructions=(
            "You are ASH, an experimental AI assistant. "
            "Be helpful, clear, and friendly."
        ),
        input=messages
    )

    return response.output_text
