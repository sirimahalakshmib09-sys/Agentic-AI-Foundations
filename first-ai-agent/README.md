# AI Calculator Agent

A tool-calling AI agent built using Python, LangChain, and Google Gemini. It understands natural-language questions, selects appropriate mathematical tools, executes calculations, and returns answers.

## Overview

This project demonstrates the fundamentals of building an AI agent that interacts with custom tools to perform mathematical operations.

Instead of manually selecting functions, the AI agent interprets the user's request and decides which tool or sequence of tools is required.

## Features

- Addition of two numbers
- Subtraction of two numbers
- Multiplication of two numbers
- Division of two numbers
- Square root calculation
- Natural-language question processing
- Automatic tool selection
- Multi-step tool execution

## Tech Stack

- Python
- LangChain
- Google Gemini API
- python-dotenv

## How It Works

1. Connects to Google Gemini through LangChain.
2. Defines custom mathematical functions using LangChain's `@tool` decorator.
3. Registers the tools with an AI agent using `create_agent()`.
4. Accepts natural-language questions.
5. The agent selects and executes the required tools.
6. Returns the final answer.

## Project Structure

```text
first-ai-agent/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/sirimahalakshmib09-sys/Agentic-AI-Foundations.git
cd Agentic-AI-Foundations/first-ai-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project directory and add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

### 6. Run the agent

```bash
python main.py
```

## Example Execution

**Question 1:**

What is the sum of 5 and 3?

**Answer:**

The sum of 5 and 3 is 8.

**Question 2:**

What is 15 multiplied by 4, then subtract 10 from the result?

**Answer:**

15 multiplied by 4 is 60, and subtracting 10 gives 50.

**Question 3:**

I have a rectangle with a length of 10 and a width of 5. What is its area?

**Answer:**

The area of the rectangle is 50.

## Concepts Demonstrated

- LLM integration
- Custom tool creation
- Function calling
- AI agent creation
- Tool selection and execution
- Multi-step reasoning and tool orchestration

## Security

API keys are stored in environment variables and should never be committed to GitHub. Keep your `.env` file private.

---

Built as part of my hands-on learning journey through Oracle's Agentic AI Foundations course.