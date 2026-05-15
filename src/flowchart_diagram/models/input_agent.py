from langchain_core.messages import BaseMessage
from pydantic import BaseModel


class InputAgent(BaseModel):
    messages: list[BaseMessage]
