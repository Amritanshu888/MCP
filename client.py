## Here we will integrate the two servers connected, one is the math server and the other is the weather server.
## At the end of the day this client.py should be able to interact with this mathserver.py and weather.py
from langchain_mcp_adapters.client import MultiServerMCPClient ## This client should be a multiserver mcp client, that basically means it should support multiserver itself
from langgraph.prebuilt import create_react_agent ## In langgraph whenever i want to call any of this particular client we need to create an agent, agent will be responsible in integrating all these particular models/tools.
## Above will create a react agent based on the input the llm will act as the agent itself.
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command": "python", ## Command to execute the math server will be python
                "args": ["mathserver.py"], ## Here we are passing the file location in args, if its inside any folder i need to give entire absolute path. Make ensure correct absolute path is given
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp", # Ensure MCP server is running here --> /mcp this is where we will be able to find the entire mcp running
                "transport": "streamable_http",
            }
        } ## Here we are giving client key-value pair
    ) ## The client which we are going to create will be MultiServerMCPClient

    ## The client that we have created above will be something that will be interacting with this particular servers.

    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools() ## The client is the above client, and when we write get tools we will be getting the information of both these tools
    model = ChatGroq(model = "qwen-qwq-32b")
    ## Creating our agent
    agent = create_react_agent(
        model,tools ## Two important parameters that i need to give to create agents
    )

    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What's (3 + 5) * 12"}]}
    )

    print("Math response:", math_response['messages'][-1].content) ## Taking the messages key and then the last message available out there, and then print the content
    ## .content will give the output of the maths response

    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is the weather in California?"}]}
    )
    print("Weather response:", weather_response['messages'][-1].content)

## This main function is async so we will use asyncio to run it
asyncio.run(main())  ## Any function that is async we run it using this library which is asyncio

## When we are calling this agent it is invoking which tool, based on this particular message it will invoke math tool and u know in
## this tool the transport is stdio and that basically means this tool is going to run in the normal standard io device(input and output device) that
## is nothing but command line so that the input will directly go over there and get the output from there.
## Execute the file from the terminal: python client.py 
## U will get the output in the terminal
## LLM will answer using the tool but it will add its knowledge also in the output.

## Note: stdio is running on command-prompt and streamable_http is running on URL.