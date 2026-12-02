
RESPONSES = {
    "greeting": "Hello! I am ASH. How can I help you?",

    "gratitude": "You're welcome! I'm glad I could help.",

    "capabilities": (
        "I can recognize basic message categories "
        "using my machine-learning model."
    ),

    "help": "I'm here to help. What would you like to know?",

    "farewell": "Goodbye! See you next time."
}


def generate_response(intent):

    return RESPONSES.get(
        intent,
        "I'm still learning. Could you rephrase that?"
    )
