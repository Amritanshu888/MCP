- Initially we have an MCP Host.
- MCP Host can be: IDE, Cursor, Application that we are specifically developing.

## Claude Desktop
- Open google and search for "claude desktop download", click on the first link.
- Inside this we will be able to download claude for windows.
- Claude is just like a host, inside it we will be having MCP client to communicate with the MCP server.
- Once the download happens it a exe file just u have to click on install and then click on next next till the installation is done.
- Open the home page of the claude desktop there in the input bar on the right of "+" button u will have a button click on it, u will be able to see there are different different options like: "Demo", "weather", "duckduckgo-search", "airbnb" these are some examples of some of the MCP servers which we have integrated with this host(MCP Host) with the help of MCP client.
- MCP Host is nothing but it is just this claude desktop and internally it basically creates an MCP client inorder to communicate with various MCP servers. The above examples can be the MCP servers integrated into it.

- Inside the claude desktop on the top left we have a 3 line bar click on it there u will have file, click on file u have got a option of settings inside it click on it.
- Once we click on settings there we will go to "Developer" options(2 options will be there: "General", "Developer"), inside this developer we will be able to see that we have integrated with multiple MCP servers(that we have).
- There u click on "Edit Config", once we click on edit config, there will be one file that will open, click on that file(maybe u have to open it), the file is: "claude_desktop_config.json" will be visible once u click "Edit Config".
- Right click on that file or just click on it and u have the option to "Edit with Notepad", click on it.
- Here u will be able to see that here we have the configuration options that we have seen above("Demo", "weather", "duckduckgo-search", "airbnb"), these are the MCP servers. There in that file u have the configurations of MCP servers, here u can keep integrating multiple MCP servers. For each and every MCP server that u have u will be able to see the configurations for them written over here u communicate with the servers. The configurations are mentioned there and then automatically with the help of MCP protocol from the MCP client it will be used to communicate with the MCP server that is hosted somewhere in the service provider side.
- By going in the developer options in settings like above we can also remove the MCP servers which are available by selecting it and then deleting it.
- Then all the configurations in the "claude_desktop_config.json" file will automatically be deleted. That basically means we do not have any MCP servers right now integrated, now in order to integrate it there u click on 'Edit Config' open the same configurations file("claude_desktop_config.json") and we will try to edit it.
- Now after deleting it will show just like this:
```python
{
    "mcpServers": {}
}
```
- Initiallly this is basically blank i.e. we have not integrated anything.
- Component wise: MCP Host is ur "Claude Desktop", MCP servers we have not made any configurations as soon as we update the configurations then this MCP client with the help of MCP protocol will communicate with this MCP server.

## How do we really integrate with MCP servers ??
- Search for MCP servers on goolge, the first link which u will get will be the github link(official MCP github link).
- Open this
- Now here u will be able to see that we have so many different different options(many servers), there are third party servers that are already available, we have a list of MCP servers available over there, so we can use this kind of MCP servers.
- Let's say i m using MCP server for Airbnb, so on google i will search for Airbnb mcp server as soon as u search it u will get the airbnb mcp server github link on top, open it, when u go down u will know what all functionality it is providing i.e. the tools integrated over here we have two tools: 1. airbnb_search 2. airbnb_listing_details.
- Now in order to integrate this MCP server with my claude desktop what i have to do.
- There i will go down and there is a option of this under the header "Setup", saying Installing on Claude Desktop.
- It will give u entire details of how to integrate: For airbnd MCP server it is saying, before starting make ensure Node.js is installed on ur desktop for npx to work, when it will give a certain code/command to be added in the claude_desktop_config.json file.
- Why installing node.js, bcoz the command being used above uses npx.
- Copy and paste the code/command in the file.
- This is the way of integrating any number of MCP servers just by updating claude_desktop_config.json file.
- Similarily there are different IDE's(other than claude) there we have different ways of integrating it.
- Once the integration of airbnb is done we need to save it.

- Then again in claude go to settings --> developer ---> Here ur Airbnb is running.

## Will we be able to use Airbnb ??
- Go to claude desktop on the right of "+" button in search bar we have a button click on it there we will get airbnb, just click on it u will see which all tools it is providing.
- Now we will search: "Hey list down all the best hotels using airbnb search for San Jose California".
- Now while generating response it will ask u: "Claude will like to use an external integration", u will have 3 options: Decline, Allow Always, Allow Once. This integration is the integration with the MCP server that we have done and that MCP server is nothing but airbnb. Choose Allow Once, not allow Always bcoz i have to probably go ahead and check it out.

## Another Integration
- Search for duck duck go search MCP server.
- Rest all is in the similiar way as above in the previous example.
- Note MCP servers that u are adding/integrating they all need to be seperated by comma.

## Smithery.ai website
- There we have so many different kind of MCP servers that are available. 
