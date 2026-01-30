- In this platform i.e. smithery.ai it is basically like an aggregator of various MCP servers of different different service providers.
- Many companies who are the service providers are following this protocol so that people who are actually using this protocol and building there MCP client will be able to integrate with this kind of services itself.
- Here different kinds of MCP servers will be organized based on different different tasks.
- This will be very very handy bcoz at the end of the day we require some kind of configuration to be integrated in our client i.e. our Host so that we will be able to use those MCP server itself.

## How to integrate MCP server from Smithery.ai
- There among multiple tools there are some of the web search tool under that we have got an MCP server for DuckDuck Go Search click on it and open it on new tab, along with the this we can directly search the MCP server from the main home page.
- We clicked on DuckDuckGo search there we get a URL this is the MCP server URL, below we have some of the explanation about this MCP server.
- Then we have some of the tools what all tools it actually provides one is the search tool and the other one is the fetch content tool.
- Under API section we have the info about the API for duckduck go search.
- We have to use this MCP server in integration with our Host.
- Host that we have installed are two: 1. Claude Desktop 2. Cursor

## How do we go and integrate this ??
- So after u click on DuckDuckGo search on the right hand side there is something called as install section and here u have 3 important options: Auto, Json, URL.
- Below there is written Choose a client to get started.
- There u search for Clients and click on Claude Desktop, once u do this u have selected ur particular client and now u have 'Auto', 'Json' and 'URL'.
- In auto u can directly go and copy the entire command in the terminal to use it.
- Or u can also integrate this as a configuration directly into ur claude desktop for this u can go ahead and click on json.
- Once u click on json there are 3 important information: Mac/Linux, Windows, WSL.
- There we choose for windows, we will get the command(configuration) that u need to copy and paste over there in the 'claude_desktop_config.json' file.

## Process
- Go to claude desktop, on the top left we have 3 lines button click on it then go to file then settings there we choose developer, then we click on 'Edit Config' ---> There we will open 'claude_desktop_config.json' file, while opening we have to right click and then click on 'Edit With Notepad', there u will get all ur servers that are already available.
- After this add ur copied configuration in the 'claude_desktop_config.json' file.
- Save the changes
- As soon as u do the update the changes will not be directly reflected, for changes to occur u need to open the Task Manager and then forcefully close the Claude and then again open it --> So now changes will be reflected.

## Note:
- In Smithery.ai we also have the option to click on MCP server then open it on a new tab and then try it in the Playground.
- Once u click on try in playground, it will search for server, connect to it(connect the server in the playground) so that u can test it.
- There in the playground once its connected to the server u can enter queries and search about it to test it.

## Doing the Same thing in Cursor IDE
- Click on the MCP server in the Smithery.ai open the server in the new tab, there under Install we will have 3 options: Auto, Json, URL, choose auto and then under auto it will ask us to choose a client, search for 'Cursor' and select it, w.r.t cursor ide choose json i.e configuration in json format, there u also have to select windows below and below this u will have ur entire command for the MCP server integration.
- Copy the command, open my Cursor IDE.
- Go to file ---> preferences ----> Cursor Settings
- After u go to cursor settings there are a lot of options like: General, Features, Models, Rules, MCP, Indexing, Beta.
- There u click on MCP and u can see that how many different kinds of MCP's we have added, u can also enable and disable the MCP's over here. From there we can also delete the MCP servers.
- If u want to add another new MCP on the top right u have a button "Add new global MCP server" just click on it and here u will be having a file that will get opened "mcp.json" file from where u can add MCP servers. And here the functionality is almost same like how we added in claude desktop the similiar kind of configuration we can also add it over here.
- U can also create a code folder and while opening it u can choose the option to open it with Cursor IDE(which is like a wrapper around VsCode).
- Just like we open a workspace using VsCode we can similarily open this folder using Cursor also(like the same way in VsCode).
- Once u open Cursor IDE go to files ---> Preferences ----> Cursor Settings ----> MCP ----> There u click on "Add new global MCP server". ---> mcp.json file will get open, there add the command/configuration over there, these configurations/commands need to be seperated by commas. Ur MCP server which u have added will be enabled.
- There in the Cursor IDE itself we can do some chat with search bar in the right: Do some search on Agentic AI with exa search.
- When it will call MCP tool click on "Run Tool", it will use the tool and generate the response after that.

## Note:
- Vs Code can also be selected as IDE, just like we have done above: Claude, Cursor, there after selecting VsCode we will select json and get the command for that.