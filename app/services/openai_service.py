import requests
from app.config.config import API_ENDPOINT, API_KEY

class OpenAIService:
    def __init__(self):
        self.api_endpoint = API_ENDPOINT
        self.api_key = API_KEY

    def call_openai_api(self, user_message):
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}'
        }
        data = {
            "messages": [
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "max_tokens": 4096,
            "temperature": 1,
            "top_p": 1,
            "model": "gpt-4o"
        }
        response = requests.post(self.api_endpoint, headers=headers, json=data)
        if response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()
