import requests

API_KEY = "AIzaSyDRpCrSfH5Mn8NzN3o549n8cXEDNZqXLHc"
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

headers = {
    "Content-Type": "application/json",
    "X-goog-api-key": API_KEY
}

print("Set the assistant's system message:")
system_msg = input()
print("Your Gemini assistant is ready! Type 'quit()' to exit.")

# Maintain conversation history as a list of dicts with "role" and "content"
conversation = [{"role": "system", "content": system_msg}]

while True:
    user_input = input("> ")
    if user_input.strip().lower() == "quit()":
        print("Goodbye!")
        break

    # Add user message to conversation
    conversation.append({"role": "user", "content": user_input})

    # Gemini API expects "contents" with text parts; to simulate chat history,
    # we concatenate previous messages with roles (simple approach)
    # Or just send the latest user message if you want to keep it simple.

    # Here we join all messages for context (could be refined)
    prompt_text = ""
    for msg in conversation:
        role = msg["role"]
        content = msg["content"]
        prompt_text += f"{role}: {content}\n"

    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt_text
                    }
                ]
            }
        ]
    }

    response = requests.post(URL, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()
        try:
            reply = result["candidates"][0]["content"]["parts"][0]["text"]
            print("\n" + reply + "\n")
            # Add assistant reply to conversation history
            conversation.append({"role": "assistant", "content": reply})
        except (KeyError, IndexError):
            print("Unexpected response format:", result)
    else:
        print(f"Error {response.status_code}: {response.text}")
