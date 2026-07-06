from state import ChatState


def input_agent(state: ChatState) -> ChatState:
    """
    Processes the user's input before sending it to the chat agent.
    """

    message = state["user_message"].strip()

    if not message:
        state["ai_response"] = "Please enter a message."
        return state

    # Clean the input
    state["user_message"] = message

    return state