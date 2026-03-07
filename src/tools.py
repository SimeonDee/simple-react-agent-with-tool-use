from typing import Union
from langchain_community.tools import (
    DuckDuckGoSearchResults,
    WikipediaQueryRun,
)
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import tool

# Tools
ddg_tool = DuckDuckGoSearchResults()
wiki_tool = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())


# Custom tool
@tool("fetch_record_tool")
def fetch_records_tool(id: int) -> Union[str, dict]:
    """This tool fetches a customer record given the id.

    Args:
        id (int): The id of the customer whose record should be fetched.

    Returns:
        Union[str, dict]: a dictionary of found record or a string
            showing that no record was found for the supplied id.
    """
    records = [
        {"id": 1, "name": "Wale", "gender": "male", "age": 23},
        {"id": 2, "name": "Tayo", "gender": "female", "age": 27},
        {"id": 3, "name": "Titi", "gender": "female", "age": 32},
        {"id": 4, "name": "Badejo", "gender": "male", "age": 12},
    ]

    found_record = list(filter(lambda x: x["id"] == id, records))
    if not found_record:
        return "No record found with the provided id"
    else:
        return found_record[0]


tools = [ddg_tool, wiki_tool, fetch_records_tool]

# result = ddg_tool.invoke("MACOS version history")
# print(result)
# result = fetch_records_tool.invoke({"id": 20})
# print(result)
