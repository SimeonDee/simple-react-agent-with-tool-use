import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from tools import ddg_tool, wiki_tool, fetch_records_tool

load_dotenv()

if os.getenv("OPENAI_API_KEY"):
    print("OpenAI API Key set successfully.")
else:
    raise ValueError("OPENAI_API_KEY environment variable not set.")

# Tools list
tools = [ddg_tool, wiki_tool, fetch_records_tool]

# LLM Instantiation (with tools)
llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini"),
    temperature=0.7,
)
llm_with_tools = llm.bind_tools(tools)
