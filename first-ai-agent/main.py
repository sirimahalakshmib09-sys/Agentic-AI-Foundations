from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()
import math
model=init_chat_model("google_genai:gemini-3.5-flash-lite")
@tool
def add(a:float,b:float)->float:
    """Add two numbers together.Use for addition operations."""
    return a+b
@tool
def multiply(a:float,b:float)->float:
    """Multiply two numbers together.Use for multiplication operations."""
    return a*b
@tool
def divide(a:float,b:float)->float:
    """Divide two numbers together.Use for division operations."""
    if b==0:
        raise ValueError("Cannot divide by zero.")
    return a/b
@tool
def subtract(a:float,b:float)->float:
    """Subtract two numbers together.Use for subtraction operations."""
    return a-b
@tool
def square_root(a:float)->float:
    """Calculate the square root of a number.Use for square root operations."""
    if a<0:
        raise ValueError("Cannot calculate square root of negative number.")
    return math.sqrt(a)
agent=create_agent(model=model,tools=[add,multiply,divide,subtract,square_root])
def run_agent(question:str):
    """Run the agent with the given question."""
    print(f"User: {question}")
    print("-"*50)
    result=agent.invoke({
        "messages": [("user", question)]
    })
    print(f"Agent: {result['messages'][-1].content[0]['text']}")
run_agent("What is the sum of 5 and 3?")
run_agent("What is 15 multiplied by 4,then subtract 10 from the result?")
run_agent("I have a rectangle with a length of 10 and a width of 5. What is the area of the rectangle?")
