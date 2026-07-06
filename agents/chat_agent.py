from state import ChatState
from utils.groq import generate_response


def chat_agent(state: ChatState) -> ChatState:
    """
    Sends the user's message to Gemini
    and stores the AI response.
    """

    if state.get("ai_response"):
        return state

    response = generate_response(state["user_message"])

    state["ai_response"] = response

    return state