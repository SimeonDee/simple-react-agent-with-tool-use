import datetime
from langchain_core.messages import (
    AIMessage,
    ToolMessage,
)
from langchain_core.prompts import ChatPromptTemplate
from schemas import GraphStateSchema

from tools import wiki_tool, ddg_tool, tools
from llms import llm_with_tools
from prompts import SYSTEM_PROMPT


# Nodes
def llm_node(state: GraphStateSchema) -> GraphStateSchema:
    """This node represents the LLM that processes user query."""
    messages = state.messages

    CURRENT_TIME = datetime.now().strftime(
        "%B %d, %Y, %I:%M %p",
    )  # March 06, 2026, 09:16 PM
    system_prompt = SYSTEM_PROMPT.format(
        CURRENT_TIME,
        wiki_tool.name,
        ddg_tool.name,
    )
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", {input}),
        ]
    )
    chain = prompt | llm_with_tools
    response = chain.invoke({"input": messages})
    return state.model_copy(
        update={
            "messages": AIMessage(content=response.content),
        }
    )


def tool_node(state: GraphStateSchema) -> GraphStateSchema:
    """This node handles tool calls."""
    tools_by_name = {tool.name: tool for tool in tools}
    messages = state.messages
    last_message = messages[-1]
    tool_results = []

    for tool_call in last_message.tool_calls:
        tool = tools_by_name[tool_call["name"]]
        tool_result = tool.invoke(tool_call["args"])
        tool_results.append(
            ToolMessage(
                content=tool_result,
                tool_call_id=tool_call["id"],
            )
        )

    messages = messages + tool_results
    return state.model_copy(update={"messages": messages})


def if_tool_call(state: GraphStateSchema) -> str:
    """This function checks if current message is a tool call or not."""
    last_message = state.messages[-1]
    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "tool_call"
    else:
        return "end"
