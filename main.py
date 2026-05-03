import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT="You are a helpful and concise assistant, answer clearly and ask follow up questions when needed."

conversation_history = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]

def chat(user_message):
    conversation_history.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = client.chat.completions.create(
        messages=conversation_history,
        model="llama-3.3-70b-versatile",
        max_tokens=1024,
    )

    assistant_message = response.choices[0].message.content

    conversation_history.append(
        {
            "role": "assistant",
            "content": assistant_message
        }
    )

    return assistant_message

def main():
    print("Chat CLI - type 'quit' to exit, 'reset' to clear memory \n")

    while(True):
        user_input = input("You: ").strip()

        if not user_input:
            continue
        if user_input.lower() == "quit":
            print("GoodBye!!")
            break
        if user_input.lower() == "reset":
            conversation_history.clear()
            conversation_history.append(
                {
                    "role": "user",
                    "content": SYSTEM_PROMPT
                }
            )
            print("Memory cleared!!")
            continue

        response = chat(user_input)
        print(f"\nBot: {response}\n")

if __name__ == "__main__":
    main()

