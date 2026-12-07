"""Local AI Assistant — Gradio chat UI backed by Ollama (qwen3:14b)."""

import gradio as gr
import ollama

MODEL_NAME = "qwen3:14b"

SYSTEM_PROMPT = (
    "You are a helpful local thinking assistant running entirely on the user's machine. "
    "Reason carefully, explain your thinking clearly, and provide accurate answers. "
    "When asked to write code, include a brief explanation with the solution."
)


def chat(message: str, history: list) -> str:
    """Send the conversation to Ollama and return the assistant reply."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for item in history:
        if isinstance(item, dict):
            role = item.get("role")
            content = item.get("content")
            if role in ("user", "assistant") and content:
                messages.append({"role": role, "content": content})
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            user_msg, assistant_msg = item
            if user_msg:
                messages.append({"role": "user", "content": user_msg})
            if assistant_msg:
                messages.append({"role": "assistant", "content": assistant_msg})

    messages.append({"role": "user", "content": message})

    response = ollama.chat(model=MODEL_NAME, messages=messages)
    return response["message"]["content"]


demo = gr.ChatInterface(
    fn=chat,
    title="Local AI Assistant",
    description=(
        f"Thinking chat assistant powered by **{MODEL_NAME}** via Ollama. "
        "Everything runs locally on your machine."
    ),
    examples=[
        "Write a Python function that checks if a number is prime and include a short explanation.",
        "Explain the difference between supervised and unsupervised learning.",
        "Summarize how a neural network learns from data.",
    ],
    type="messages",
)

if __name__ == "__main__":
    demo.launch()
