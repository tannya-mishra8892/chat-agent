from typing import TypedDict


class ChatState(TypedDict):
    """
    State shared across the LangGraph workflow.
    """

    user_message: str
    ai_response: str