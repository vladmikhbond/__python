from pydantic import BaseModel


class Message(BaseModel):
    text: str
    sign: str
    when: str