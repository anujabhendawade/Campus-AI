
from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)
from dotenv import load_dotenv
import json
from pathlib import Path

# Load API key
load_dotenv()

# Initialize Groq model
model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq"
)

# File location
history_file = Path(__file__).with_name("chat_history.json")

# System message
messages = [
    SystemMessage(content="You are a helpful assistant.")
]

# Load previous conversations
if history_file.exists():
    try:
        saved_messages = json.loads(
            history_file.read_text(encoding="utf-8")
        )

        for item in saved_messages:
            if item["role"] == "user":
                messages.append(
                    HumanMessage(content=item["content"])
                )
            elif item["role"] == "assistant":
                messages.append(
                    AIMessage(content=item["content"])
                )

        print("Previous chat history loaded!")

    except (json.JSONDecodeError, KeyError, TypeError):
        print("Could not load old history. Starting a new chat.")

# Save conversations
def save_history():
    history = []

    for message in messages:
        if isinstance(message, HumanMessage):
            history.append({
                "role": "user",
                "content": message.content
            })

        elif isinstance(message, AIMessage):
            history.append({
                "role": "assistant",
                "content": message.content
            })

    history_file.write_text(
        json.dumps(history, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


print("Welcome to KIT. Type 0 to exit.")

while True:
    prompt = input("YOU: ")

    if prompt.strip() == "0":
        save_history()
        print("Chat history saved. Goodbye!")
        break

    messages.append(HumanMessage(content=prompt))

    try:
        response = model.invoke(messages)

        messages.append(AIMessage(content=response.content))

        print("BOT:", response.content)

        save_history()

    except Exception as e:
        print("Error:", e)
        messages.pop()
