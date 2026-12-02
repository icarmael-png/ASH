
import streamlit as st
from openai import OpenAI


def get_ai_response(messages):

    api_key = st.secrets.get("OPENAI_API_KEY")

    if not api_key:
        return (
            "ASH AI is not connected yet. "
            "The API key has not been configured."
        )

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model="gpt-5.5",
        instructions=(
            "You are ASH, an experimental AI assistant. "
            "Be helpful, clear, and friendly. "
            "Your identity is ASH, not ChatGPT."
        ),
        input=messages
    )

    return response.output_text
