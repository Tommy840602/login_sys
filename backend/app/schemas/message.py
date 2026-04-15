from pydantic import BaseModel, Field


class MessageCreateRequest(BaseModel):
    receiver_user_id: str
    content: str = Field(min_length=1, max_length=2000)