from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather") ## This time my server name is "Weather"

## Creating my MCP Tool
## In a real world scenario if i talk about that this is my MCP Server and i want to probably take an input and give the weather of
## the specific location that is the code i m going to write it over here, but for right now we are just going and defining something
@mcp.tool()
async def get_weather(location:str)->str:
    """Get the weather location"""
    ## Now here this can be any code, this can be code which will be interacting with some kind of 3rd party API and getting the weather.
    ## For right now we will just return some constant value.
    return "It's always raining in California" ## This is just an example
    ## Here u can write any code for interacting with some kind of API's.

if __name__ == "__main__":
    mcp.run(transport="streamable-http") ## Running on streamable-http means it is running on some url and we will be integrating it in client.py

## What does transport "streamable-http" actually mean ??
## Open ur terminal: Inside it just run the command: python weather.py
## Here u will be able to see that this entire application/server is running in this particular URL which will be showed there,
## when we use "streamable-http" transport what it is going to do is that it is going to run as an API service itself.
## Similarily if i go and run mathserver in stdio it will not run like that(like an API service). It will not run in any kind of HTTP protocol
## but instead it uses standard input and output.
## If we execute in terminal: python mathserver.py here u will see that nothing is happening that basically means that internally
## as a command prompt it is getting executed.
## But in weather.py with the help of transport="streamable-http" here u can see that it is working it is running in the form of an API
## with the particular URL displayed over there.
## Here above after transport we can also setup the URL and all and we can also setup the Port. If not mentioned it will take by default(port and URL on localhost).

