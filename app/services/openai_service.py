import requests
from app.config.config import API_ENDPOINT, API_KEY
from app.utils.prompt_util import PromptUtil
import random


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

    def get_score(self, request):

        prompt = PromptUtil.create_compatibility_score_prompt(request)

        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}'
        }
        data = {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 4096,
            "temperature": 1,
            "top_p": 1,
            "model": "gpt-4o"
        }
        response = requests.post(self.api_endpoint, headers=headers, json=data)

        if response.status_code == 200:
            # response_data = response.json()
            # # Assuming the response contains the scores in the expected format
            # scores = response_data.get("score", [])

            response_data = response.json()  # Assuming response is the requests.Response object
            # choices = response_data.get("choices", [])
            #
            # message_content = ""
            # if choices:
            #     message_content = choices[0].get("message", {}).get("content", "")
            #     # Now you can process message_content to extract the score
            #     print(message_content)
            #
            # # Append scores to the request itineraries
            # for itinerary in request.get("itineraries", []):
            #     for score_item in message_content:
            #         if itinerary.get("itineraryId") == score_item.get("itineraryId"):
            #             itinerary["score"] = score_item.get("score")
            
            mock_response = self.mock_compatibility_score(request)



            return mock_response  # Return the modified request with appended scores
        else:
            response.raise_for_status()

    def mock_compatibility_score(self, request_json):
        # Iterate over each itinerary and append a random score
        for itinerary in request_json.get('itineraries', []):
            itinerary_id = itinerary.get('id')
            if itinerary_id is not None:
                itinerary["score"] = round(random.uniform(80, 100), 2)  # Add score with two decimal places

        return request_json  # Return the modified request with scores