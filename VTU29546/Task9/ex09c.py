import requests
import gradio as gr

API_KEY = "AIzaSyDRpCrSfH5Mn8NzN3o549n8cXEDNZqXLHc"
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

headers = {
    "Content-Type": "application/json",
    "X-goog-api-key": API_KEY
}

# We'll maintain conversation history here
messages = [{"role": "system", "content": "You are a financial expert specializing in real estate investment and negotiation."}]

def CustomGeminiChat(user_input):
    messages.append({"role": "user", "content": user_input})
    
    # Build prompt by concatenating the conversation history with roles
    prompt_text = ""
    for msg in messages:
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
            messages.append({"role": "assistant", "content": reply})
            return reply
        except (KeyError, IndexError):
            return "Error: Unexpected response structure."
    else:
        return f"API Error {response.status_code}: {response.text}"

# Gradio Interface
demo = gr.Interface(
    fn=CustomGeminiChat,
    inputs="text",
    outputs="text",
    title="INTELLIGENT CHATBOT"
)

demo.launch(share=True)
