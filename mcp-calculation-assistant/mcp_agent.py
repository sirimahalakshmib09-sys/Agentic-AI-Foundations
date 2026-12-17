import os
import sys
import asyncio
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

#Load APi key from the first project's .env
current_dir=os.path.dirname(os.path.abspath(__file__))
env_path=os.path.join(current_dir, "..","first-ai-agent",".env")
load_dotenv(env_path)

#Initialize the model
model=init_chat_model("google_genai:gemini-3.5-flash-lite")

async def main():
    #Locate the MCP server
    server_path=os.path.join(current_dir,"mcp-math-server.py")

    #Connect to the MCP server
    client=MultiServerMCPClient(
        {
            "math":{
                "command":sys.executable,
                "args":[server_path],
                "transport":"stdio",
            },
        }
    )

    #Discoer tools from the MCP server
    tools=await client.get_tools()

    print("="*55)
    print("MCP Agent - Tools discovered from MCP Server")
    print("="*55)

    print(f"\nFound {len(tools)} tools:\n")

    for t in tools:
        print(f"{t.name}: {t.description}")

    #Create the AI agent
    agent=create_agent(model=model,tools=tools)

    #Execute a question
    result=await agent.ainvoke(
        {
            "messages":[
               ("user", "Calculate the square root of -25.")

            ]
        }
    )

    print("\nAgent Response:")
    print(result["messages"][-1].content)

if __name__=="__main__":
    asyncio.run(main())
