"""
Entry point for the `mcp` command-line tool (MCP SDK 2 expects `file.py:object`):

    mcp dev mcp_app.py:mcp
    mcp install mcp_app.py:mcp --name "Task Manager"
"""
from server.server import TaskManagerMCPServer

mcp = TaskManagerMCPServer().mcp
