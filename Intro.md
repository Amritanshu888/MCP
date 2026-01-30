## What is MCP ??
- MCP is an open protocol that standardizes how application provide context to LLMs. Think of MCP like a USB-C port for AI applications. Just as USB-C provides a standardized way to connect your devices to various peripherals and accessories, MCP provides a standardized way to connect AI models to different data sources and tools.

- Before MCP we used to probably use Rest API's also, and before if u see we have explored libraries like LangChain and LangGraph there if we try to call any type of tools we specifically use API Services.

- Idea Behind API: If i m building a simple website then in website u specifically have a client side and u have a server where ur entire webiste is basically hosted lets say my website URL is: https://something.in , now inside this particular website u will see that u have different different urls like: /login, /liveclasses, /courses. --> These are the specific URL's that are existing in my website.

- When i say client and i say website is my server, usually what happens is that whenever u specifically make a request here the protocol that we are using is Https protocol, so whenever u make a https protocol this is basically the protocol that we use to communicate with the server, now in return we get some response. Now this response is very much important.

- In web development we use various kinds of request: /get request, /put request, /post request ---> Various requests that we use in Http protocol itself.
- If i m hitting a website this is basically a get request, then we get a response and the entire web page is basically displayed in our browser.
- Based on the request in return we may be getting response in the form of json.
- And if getting response in form of json that means we are using Rest API's.

- Postman: Its used to check Rest API itself. We have swagger documentation, different tools we have inorder to test rest api.
- Most common rest api techniques we use is Rest API's.

## How this is different from Model Context Protocol ??
- In most of the generative ai and agentic ai applications, let's say i go ahead and create a generative ai applications, let's say i go ahead and i m creating a ai assistant and this ai assistant basically has a kind of a llm model and let's say i have another application which uses agentic ai.
- In agentic ai we know that we create a multistate/stateful ai agents and this ai agents is basically responsible in solving some complex workflows.
- In agentic ai applications if u are using LangGraph as a library, in langgraph library whenever we create some application we follow a graph like structure. Graph structure has seperate nodes, tools condition. ---> I m solving this in the form of graph.
- This graph like structure is basically a workflow structure.
- In langgraph graph sturcture/workflow structure every node is considered as an ai agent, here one ai agent is communicating with other ai agent. And internally inside these nodes we may be calling some kind of tools. Tool call can be some external services, it can be different different tools like web search, wikipedia search, it may be any third party tools. And this third party tool is basically integrated in the form of Rest API's.
- Similarily if i consider a simple generative ai application here i have an "AI Assistant" this ai assistant has some kind of LLM model, here we give an input and this basically gives us an output.
- But what if my Ai assistant requires some kind of third party external sources. Like it is basically connected to a RAG database.
- There may be scenarios where it may be interacting to a RAG database, it may also be interacting with the third party tools.
- This communication is basically happening in the form of Rest API's.
- The tools by which the llm is integrated is basically given by a third party company.
- Let's say this tool is nothing but wikipedia, now w.r.t wikipedia this tool is created by some company let's say wikipedia company itself and they are exposing this tool in the form of rest api to this particular ai assistant.
- When any changes happen in this particular tool from the third party company, then what we really need to do is that we need to update our code here.
- Whenever any company who are providing these tools and services(there are various other tools and services like Arxiv, Wikipedia, RAGDb, it can be a vector database, it can be a duck duck go search) these are basically managed by the 3rd party company only, so when they were making some updates in this tool, parallely we needed to update all the code w.r.t the Rest API's, w.r.t integrating with this specific tools, and that was a major challenge bcoz they were regularly bringing a lot of updates.

- Now what did Anthropic do with bringing MCP, how are they solving the above problem ??
- Now here with the help of MCP what has basically happened is that now let's say u have this AI Assistant or LLM, and here u have multiple tools, before this AI assistant was connected to these tools, so now what this MCP protocol basically says that, hey we are not going to directly communicate with the tool with the help of Rest API, instead what we are basically going to do is that we are going to use an another protocol which is called as MCP protocol and then this AI Assistant/LLM's will use this MCP protocol to further communicate with these tools.

## Why instead of Rest API we are using this MCP protocol to communicate ?? What's the advantage ??
- Why they came up with this MCP protocol ??
- After bringing this MCP protocol what has happended is that companies who are focusing on developing these tools, this will be entirely managed by the service providers.
- Even though they make any kind of changes they have to just adhere to this particular protocol, and from the client end we just have to adhere this protocol, write the code and integrate.
- That basically means, even though in the future any number of changes that may come over here in the tool we need not make any changes in the connection between AI Assistant and MCP protocol, bcoz here we are using MCP protocol standard and connect to these types of tools.
- Here service providers are making the changes and we do not have to make any changes from the client end.
- From the client end we just have to do this integration wherein we are specifically using MCP protocol itself.
- MCP is just like a USB(it's a connecting medium).
- Whatever changes service providers make in there tool, they need to make ensure they follow this compliance which is MCP protocol, the changes and tools will be compatible to the MCP protocol, and from the client side also we are connecting our AI Assistant through this MCP protocol.

- Here service providers will be managing these tools they will be making 100s of changes, but we do not have to make any changes from the client side inorder to call these services. This will only happen if we are following this MCP Protocol.

- LLM's we can integrate with MCP and then we can connect with over various tools.

## Important Components Of MCP
- If u are trying to develop ur own MCP server, what are the important components, how those components work together in terms of interaction and all, and how do they help in building generative AI applications.
- Important Components in MCP:
- 1. MCP Client
- 2. MCP Host
- 3. MCP Server

## MCP Client
- We build MCP client inside this MCP Host.

## MCP Host
- MCP Host can be ur IDE(from the client end what u are specifically using), it can be Claude Desktop, it can be ur cursor IDE, or it can also be any application u are building, from this specific application u want to communicate with an MCP Tool.
- Let's say we have a certain set of block's which are our MCP servers.
- Let's say we have a certain set of services like 'Code Repo', RAG Db, API's, Duck Duck Go Search.
- The blocks/MCP Servers are connected to these services.
- Server 1,2,3,4 each connected to a service mentioned above.
- With these services we need to understand how this needs to be connected to our MCP Host.
- Here the MCP Host is basically going to communicate with this server with the help of MCP client, and the protocol that is used in order to communicate over here is nothing but it is basically called as MCP protocol.
- So we basically use this MCP protocol inorder to communicate from this MCP Host with the servers and this server in short is connected to various tools and services.
- And this tools and services are provided by whom ?? By service providers i.e. the third party companies.
- One very important thing abt this is that this entire tools and services are completely managed by 'Service Providers'.
- Here whatever code changes happens from the service provider will happen over here(MCP Server) which we don't have to worry bcoz we will be working on building the MCP Host, MCP Client.
- Communication between the servers to this services is basically happening with the help of this protocol itself.

- Usually all the services will be provided or exposed to the MCP Host in the form of MCP Servers, and different different services are basically connected to these servers which can be probably connected to this MCP Host using some kind of MCP protocol.

## Communication between the Components
- How components communicate with each other when u have a LLM integration in a generative ai application or an agentic ai application.
- Components: MCP Host, MCP Client, MCP Servers.
- When a input is given by a user, here u know in MCP servers u may be connected to multiple services, there may be service like connected to external DB, there may be some kind of API's, there may be some kind of web search, hence different different services are connected in form of MCP servers itself.
- So when an input is coming from an Human, or from any end user, so initially what happens is that this MCP host(it can be a IDE, Cursor ID, it can be any kind of application), now as soon as the input comes to this on the MCP Host, inside this we also have a MCP Client, as soon as from the MCP client it will probably go ahead, input was given to the MCP host but in order to communicate with the MCP server we need to have an MCP client inside the host.
- Now in the first request as soon as we give a input this input goes to the MCP server and in return we get to know the information about the tools that are actually connected to the servers or that are available in the servers.
- Once we get the request what this mcp host and client does is that through this mcp client we basically use an MCP protocol and this basically communicates through this MCP server, MCP server in turn is connected to various services and then here we get the response like what all tools we are basically connected over here. These tools are services.
- Once the response comes back to the MCP host then the question/input that we have basically asked along with all the necessary or available tools that request will go to the LLM.
- Then LLM will provide the response over here "which tool to use" , LLM will give u an indication that which tool to be specifically used and once that information comes back to the MCP Host then over here for using those tools and services we go ahead and make a request to the MCP server.
- In initial call we get to know/information about the tools it is connected to. Then we send that information from the MCP Host(inside this MCP client) to the LLM, information contains I/P + Tools which is sended to the LLM, from there we get a response from LLM telling which tools to specifically use to solve the problem this response is sended back to the MCP Host. Then the MCP Host will hit those MCP servers which is connected to that services/tools.
- Then it will get the response from the MCP server and give it back to the MCP Host, now once u get that response that response is nothing but it is basically the context that is needed to be provided to the LLM.
- MCP for my LLM is like a third party tools which is connected through some API and this API is giving back to me some response, and this response is nothing but it is used as a context to my LLM. If LLM get the right kind of context at the end of the day we will be able to get a better output.
- This is how the entire communication will happen.

## Summary of Above
- At the end of the day we are implementing MCPs so that we will be able to communicate with some kind of tools and service providers where this is completely managed by the service providers itself. All we have to do from the MCP host is that we implement MCP protocol and communicate with this.
- A soon as my input goes to this first the MCP host from the MCP client which is basically connected to the MCP server will make a request over here and it will try to find out which tool it(MCP servers) is basically connected to.
- Now once it(MCP Host inside which we have MCP client) gets the response, then along with the input and the tools information it is sended to the LLM, and the LLM will decide which tools to use ---> This will be decided by the LLM based on the input that we have given. Once this happens then the MCP client what it does is that it makes a request to the MCP server to that specific tool(the tool decided to be used) and gets the response, once we get the response that response is nothing but the context which is needed to be given to the LLM.
- This context is then given to the LLM(from the MCP Host(Inside this MCP Client)), then based on this context and the input(initially given) LLM will summarize and probably give u the output and this output will be the most accurate output bcoz here we are also getting the context.
- All the communication is happening through the MCP protocol.

## If there was nothing like MCP
- Then the LLM was making a request to tools it can be API and it was getting that particular response and this respone was being used for the context.

## Major Advantage of using MCP
- In MCP the servers the entire tools are basically handled by the service providers, any number of code changes that is basically happening over here the company service provider will do it.
- From our end we don't need to do any kind of code changes bcoz we are just directly using the MCP protocol inorder to communicate with this.

## Note
- MCP client is nothing but some kind of code where we are basically using the MCP protocol to communicate with the MCP servers.