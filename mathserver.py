## Here we are creating one MCP server
from mcp.server.fastmcp import FastMCP

## Initializing this MCP
mcp = FastMCP("Math") ## Inside this we have given our server name which is "Math"
## "Math" is just a basic server name over here.

## Creating first tool which is present inside this server("Math" server)
@mcp.tool()
def add(a:int, b:int)->int:
    ## Here we will provide some docstring and based on this docstring llm will be able to understand which tool to call
    """
    Add Two Numbers
    """
    return a + b

@mcp.tool()
def multiply(a:int, b:int)-> int:
    """Multiply two numbers"""
    return a*b

## I m planning to create this MCP server w.r.t this addition, multiplication or any kind of tool on the transport stdio.
## What this stdio transport basically means ?? What u will be able to do from it ??
## The transport = "stdio" argument tells the server to:
## Use standard input/output (stdin and stdout) to recieve and respond to tool function calls.
## When we say input, output the standard input/output it is like if this is a server and it is running this will specifically run
## in some kind of command prompt let's say in one of the scenario what we can do is that i have a client and i want that client to
## interact with that particular server then what we will do if we have written this transport = 'stdio' we will run this particular file directly
## in the command prompt and get the input and output there itself.
## Let's say i want to probably give an input, input should go w.r.t the command line itself hit any function and get the response
## out there and then client should be able to read the information out directly from the stdio --> i.e. from command prompt itself.

if __name__ == "__main__":
    mcp.run(transport='stdio') ## Here we are going to run this entire application of MCP using the transport == 'stdio'

## Here we have used the transport = 'stdio'
## This kind of thing is very helpful if u really want to test out things locally u have ur server executed in the local itself
## and u really want to go ahead and test it with the client so at that point of time u can use stdio.