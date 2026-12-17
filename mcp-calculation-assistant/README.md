# MCP Calculation Assistant

A tool-enabled AI agent built using Model Context Protocol (MCP), LangChain, and Google Gemini.

This project demonstrates how an AI agent connects to an external MCP server, discovers available tools, and uses them to solve mathematical problems.

## Features

- MCP server using FastMCP
- Dynamic tool discovery
- Addition, subtraction, multiplication, and division
- Square root calculation
- Multi-step calculations
- Basic error handling

## Technologies

- Python
- Model Context Protocol (MCP)
- LangChain
- LangChain MCP Adapters
- Google Gemini

## Project Files

- `mcp-math-server.py`: Defines and exposes mathematical tools.
- `mcp_agent.py`: Connects to the MCP server and runs the AI agent.
- `requirements.txt`: Project dependencies.

## Run the Project

Activate the Python virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the agent:

```bash
python mcp_agent.py
```

## Learning Outcomes

- Understanding MCP architecture
- Creating an MCP server
- Exposing tools through MCP
- Connecting an MCP client
- Discovering and invoking tools
- Building an AI agent with external tools

**Course:** Oracle Agentic AI Foundations