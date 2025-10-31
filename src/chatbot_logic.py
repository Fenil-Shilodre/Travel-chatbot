from src.openrouter_client import ask_openrouter

def get_chat_response(user_input: str) -> str:
    return ask_openrouter(user_input)
