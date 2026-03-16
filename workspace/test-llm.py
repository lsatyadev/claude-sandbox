import requests
import os

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
    "Content-Type": "application/json"
}

data = {
    "model": os.getenv("MODEL"),
    "messages": [
        {"role": "user", "content": "Explain Docker in simple terms"}
    ]
}

response = requests.post(url, headers=headers, json=data)

print(response.json())