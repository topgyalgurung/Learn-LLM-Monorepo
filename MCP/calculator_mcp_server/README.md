# Calculator MCP Demo

Learning examples for MCP tools, resources, prompts, HTTP and STDIO clients, and LangChain agents.

Run these commands from `MCP/calculator_mcp_server` with your virtual environment activated.

1. Start the MCP HTTP server in the first terminal:

   ```bash
   python main.py
   ```

   Keep it running. The endpoint is `http://127.0.0.1:8000/mcp`.

2. Open another terminal, activate the same environment, and run any one of these clients:

   ```bash
   # FastMCP HTTP client
   python mcp_http_client.py

   # MCP SDK HTTP client with a LangChain agent
   python langchain_mcp/mcp_http_sdk_client.py

   # Multi-server client: HTTP and STDIO
   python langchain_mcp/MCPServerMultiClient.py
   ```

For LangChain agent examples, set `OPENAI_API_KEY` in this project's `.env` file. The key needs available API credits. Do not commit `.env`.

The multi-server client starts its STDIO server automatically. Stop the HTTP server with **Ctrl+C** when finished.
