import requests
from config import OPENROUTER_API_KEY, MODEL

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def ask_openrouter(prompt: str, model: str = MODEL) -> str:
    if not OPENROUTER_API_KEY:
        return "❌ API key not found. Please set OPENROUTER_API_KEY in your environment."

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a concise and professional travel assistant. "
                    "Answer briefly (2–3 sentences or bullet points). "
                    "Always format answers in clean Markdown using headers, bullet points, and emojis when relevant. "
                    "Keep it visually clear and organized for display in a chat interface."
                )

            },
            {"role": "user", "content": prompt},
        ],
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=data, timeout=60)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"⚠️ Error: {e}"
