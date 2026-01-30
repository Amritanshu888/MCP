- 1. How to create MCP servers from scratch. Libraries used: Langchain, In Langchain there is a library called as Langchain Adapters so that we are going to use.
- 2. How to create MCP Client.
- Whenever we talk about MCP protocol or communication with the MCP servers, there are different different transport protocol that we use.

- Now some of the transport protocol there are some kind of arguments that actually helps u to communicate with any kind of tools itself so one of the tool that we are going to use is something called as Stdio and the other tool that we will use is related to HTTP protocol.
- In this MCP server when i talk w.r.t tools, this tool one of the tool we will try to run it with the help of transport protocol stdio and the other one we will try to use the HTTP.

## Initializing Workspace using UV(Very much faster)
- uv init ---> Initializing workspace w.r.t uv package.
- In ur current working directory it will create the entire project workspace.
- Inside the workspace the pyproject.toml file will be there in that file we will have something called as dependencies which will be initially empty as we haven't installed anything in this working environment.
- Creating Virtual Environment with the help of uv:
- uv venv  --> After this ur venv environment will get created, so any packages i install i have to install inside this environment only.
- The command to activate the environment will also be displayed after u execute the command: uv venv
- The command to activate the environment: venv\Scripts\activate
- Copy, Paste and execute this command: Ur environment will be activated.
- Next step installing packages: Create requirements.txt file, now w.r.t requirements.txt just write what all libraries are required.

- Here i m going to use one MCP server which has this Add, Multiplication and we will use this transport as studio, and we will create another MCP server which will be communicating to this tool that is called as weather call API and it will use this HTTP transport mechanism.
- Transport mechanism basically means the communication between the client and the MCP server how its basically going to happen.

- To install the libraries in uv environment we write the command: uv add -r requirements.txt

- Just to confirm whether all the installation has happened or not u can go and checkout the pyproject.toml file it will have the packages installed in the dependencies section.