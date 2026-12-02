
import math
import re
import streamlit as st
from openai import OpenAI

from ash.math_engine import calculate_math


def     # Detect square root questions
    root_match = re.search(
        r"(?:square root of|root square by|sqrt)\s*\(?\s*(\d+(?:\.\d+)?)\s*\)?",
        text
    )

    if root_match:
        number = float(root_match.group(1))

        answer = math.sqrt(number)

        return f"The square root of {number:g} is approximately {answer:.6f}."

    text = message.lower().strip()

    # Detect mathematical expressions
    expression = re.sub(
        r"^(what is|calculate|compute|solve)\s+",
        "",
        text
    )

    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")

    if re.fullmatch(r"[0-9a-zA-Z_+\-*/().,%\s]+", expression):
        if re.search(r"\d", expression):
            if any(symbol in expression for symbol in "+-*/%"):
                return calculate_math(expression)

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hello! I'm ASH. How can I help you?"

    if "what can you do" in text or "who are you" in text:
        return (
            "I'm ASH, an experimental AI assistant. "
            "I'm designed to grow with new AI features."
        )

    if any(word in text for word in ["help", "assist"]):
        return "I'm ready to help. Tell me what you need."

    if any(word in text for word in ["thanks", "thank you"]):
        return "You're welcome! I'm glad I could help."

    if any(word in text for word in ["bye", "goodbye"]):
        return "Goodbye! I'll be here when you need assistance."

    return (
        "I received your message, but my offline "
        "intelligence is still developing."
    )


def get_ai_response(messages):

    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except Exception:
        return offline_response(messages[-1]["content"])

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
