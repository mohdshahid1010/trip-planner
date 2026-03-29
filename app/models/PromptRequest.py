from pydantic import BaseModel


class PromptRequest(BaseModel):
    user_message: str