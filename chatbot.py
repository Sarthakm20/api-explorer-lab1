import requests

from llm import call_model, check_api_key
from history import load_history, save_history, CONVERSATION_FILE


def run_chat(messages):

    print("Type your message:")
    while True:
        user_input = input("You: ").strip()

        if user_input == "quit":
            break

        if user_input == "":
            print("(empty message — type something first)")
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            response = call_model(messages)
        except requests.exceptions.RequestException as e:
            print(f"[Error talking to the model: {e}]")
            print("You can try again, or type 'quit' to exit.")

            messages.pop()
            continue

        messages.append({"role": "assistant", "content": response})
        print(f"Assistant: {response}")

    return messages


if __name__ == "__main__":
    
    check_api_key()

    messages = load_history(CONVERSATION_FILE)
    messages = run_chat(messages)
    save_history(CONVERSATION_FILE, messages)

    print(f"Saved to {CONVERSATION_FILE}")