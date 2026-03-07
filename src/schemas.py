from typing import Annotated
from pydantic import BaseModel, Field
from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages


# Graph State Schema setup
class GraphStateSchema(BaseModel):
    messages: list[Annotated[BaseMessage, add_messages]] = Field(
        ..., description="The list of generated responses"
    )
