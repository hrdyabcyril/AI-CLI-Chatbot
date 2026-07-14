import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

#API Configuration
URL = os.getenv("API_URL")

HEADERS = { 
    "Content-Type": "application/json"
}

MODEL = os.getenv("MODEL")

conversation = []

def get_ai_response(conversation_text):
    data = {
        "model": MODEL,
        "prompt": conversation_text,
        "stream": False
    }
    try:
        response = requests.post(
            URL,
            headers=HEADERS,
            json=data,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()
        return result["response"]
    
    except requests.exceptions.ConnectionError:
        return "Sorry! I couldn't connectto the AI server."
    
    except requests.exceptions.Timeout:
        return "The AI server took too long to respond."
    
    except Exception as e:
        return f"Error: {e}"

print("=" * 50)
print("         AI CLI Chatbot")
print("=" * 50)
print("Type 'exit' to quit.")
print("Ask me anything!\n")
while True:

    prompt = input("You: ")

    if prompt.strip() == "":
        print("Please enter a question.\n")
        continue
    

    if prompt.lower() == "exit":
        print("\nGoodbye! ")
        break

    conversation.append(f"User: {prompt}")

    conversation_text = "\n".join(conversation)

    print("\n AI is thinking....\n")

    start = time.time()

    answer = get_ai_response(conversation_text)

    end = time.time()

    print("\nAI")
    print(answer)
    print()
    print(f"Response Time: {end - start:.2f} seconds\n")

    conversation.append(f"AI: {answer}")
    if len(conversation) > 20:
        conversation = conversation[-20:]
