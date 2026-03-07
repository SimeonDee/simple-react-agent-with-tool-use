# Simple ReAct Agent with Tool Use

[![Author](https://img.shields.io/badge/Author-Adeyemi%20Adedoyin%20Simeon-blue)](https://github.com/SimeonDee)
[![Python Version](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A demonstration of building a ReAct (Reasoning and Acting) agent using LangGraph and LangChain, featuring tool integration for web search, Wikipedia queries, and custom data retrieval.

## Features

- **ReAct Agent Architecture**: Implements the Reasoning and Acting paradigm using LangGraph for structured agent workflows
- **Tool Integration**: Supports multiple tools including:
  - DuckDuckGo web search
  - Wikipedia search and queries
  - Custom record fetching tool
- **Conversation Memory**: Persistent conversation state using LangGraph's memory checkpointer
- **Streaming Responses**: Real-time response streaming for interactive user experience
- **CLI Interface**: Simple command-line interface for interacting with the agent

## Installation

### Prerequisites

- Python 3.13 or higher
- OpenAI API key

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd simple-react-agent-with-tool-use
   ```

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

## Configuration

Create a `.env` file in the project root with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

Run the agent:

```bash
python -m src.main
```

The agent will start an interactive CLI session. Enter your queries and the agent will respond using available tools when needed.

### Example Interaction

```
Hello, what can I help you with today?
Enter any one of ('quit', 'exit', or 'end') to quit.
User:
    What is the capital of France?
AI:
    The capital of France is Paris.
User:
    Search for recent news about AI
AI:
    [Agent uses DuckDuckGo search tool and provides results]
```

## Project Structure

```
src/
├── __init__.py
├── graph.py          # LangGraph workflow definition
├── llms.py           # LLM configuration and setup
├── main.py           # CLI entry point
├── nodes.py          # Graph nodes (LLM and tool nodes)
├── schemas.py        # State schema definitions
└── tools.py          # Tool definitions and implementations
```

## Architecture

The agent uses LangGraph to create a stateful workflow:

1. **LLM Node**: Processes user input and decides whether to use tools
2. **Tool Node**: Executes selected tools and returns results
3. **Conditional Edges**: Route the flow based on tool call decisions
4. **Memory**: Maintains conversation context across interactions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Dependencies

![LangChain](https://img.shields.io/pypi/v/langchain)
![LangGraph](https://img.shields.io/pypi/v/langgraph)
![OpenAI](https://img.shields.io/pypi/v/openai)
![DuckDuckGo Search](https://img.shields.io/pypi/v/duckduckgo-search)
![Wikipedia](https://img.shields.io/pypi/v/wikipedia)

- LangChain & LangGraph for agent framework
- OpenAI API for language model
- DuckDuckGo Search for web queries
- Wikipedia API for knowledge retrieval
- Python-dotenv for environment management
