from app.models.CompatibilityScore import CompatibilityScore, ScoreItem


class PromptUtil:
    @staticmethod
    def create_compatibility_score_prompt(request_json: dict) -> str:
        # Extract necessary fields from the request JSON
        user_key = request_json.get('user_key', '')
        itineraries = request_json.get('itineraries', [])

        # Create an example instance of CompatibilityScore
        example_score = CompatibilityScore(score=[
            ScoreItem(itineraryId=123, score=94.5),
            ScoreItem(itineraryId=234, score=95.6)
        ])

        # Create the prompt by appending the required text
        prompt = f"Calculate the compatibility score in decimal values for each for the user based on searchCriteria and the searchCriteria inside itineraries object, Give output in the json format - {example_score.json()}" + "\nRequest JSON: " + str(request_json)
        return prompt