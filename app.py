"""
Simple AI Chat using Azure OpenAI.

Usage:
    python app.py

The script reads configuration from a .env file (see .env.example).
Type your message and press Enter to chat. Type 'quit' or 'exit' to stop.
"""

import os

from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()


def build_client() -> AzureOpenAI:
    """Create and return an AzureOpenAI client from environment variables."""
    endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
    api_key = os.environ["AZURE_OPENAI_API_KEY"]
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")
    return AzureOpenAI(
        azure_endpoint=endpoint,
        api_key=api_key,
        api_version=api_version,
    )


def chat(client: AzureOpenAI, deployment: str, history: list[dict]) -> str:
    """Send the conversation history to Azure OpenAI and return the reply."""
    try:
        response = client.chat.completions.create(
            model=deployment,
            messages=history,
        )
    except Exception as exc:
        return f"[Error communicating with Azure OpenAI: {exc}]"
    content = response.choices[0].message.content
    return content if content is not None else ""


def main() -> None:
    """Run the interactive chat loop."""
    client = build_client()
    deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

    system_message = {
        "role": "system",
        "content": "You are a helpful AI assistant.",
    }
    history: list[dict] = [system_message]

    print("AI Chat — type 'quit' or 'exit' to stop.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        history.append({"role": "user", "content": user_input})

        reply = chat(client, deployment, history)
        print(f"AI: {reply}\n")

        history.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
