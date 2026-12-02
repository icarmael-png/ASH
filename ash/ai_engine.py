
import streamlit as st
from openai import OpenAI


def get_ai_response(messages):

    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except (KeyError, FileNotFoundError):
        return "ASH AI is not connected. API configuration is missing."

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model="gpt-6.2-sol",
        instructions=(
            "You are ASH, an independent experimental AI assistant. "
            "Your name is ASH. Be helpful, clear, and friendly."
        ),
        input=messages
    )

    return response.output_text
