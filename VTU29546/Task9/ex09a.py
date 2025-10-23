import requests

API_KEY = "AIzaSyDRpCrSfH5Mn8NzN3o549n8cXEDNZqXLHc"
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

headers = {
    "Content-Type": "application/json",
    "X-goog-api-key": API_KEY
}

data = {
    "contents": [
        {
            "parts": [
                {
                    "text": "give me 3 ideas that i could build using gemini api in 5 lines total"
                }
            ]
        }
    ]
}

response = requests.post(url, headers=headers, json=data)

if response.status_code == 200:
    result = response.json()
    try:
        generated_text = result["candidates"][0]["content"]["parts"][0]["text"]
        print("Generated response:", generated_text)
    except (KeyError, IndexError) as e:
        print("Couldn't find expected keys in response:", e)
else:
    print(f"Error {response.status_code}: {response.text}")
