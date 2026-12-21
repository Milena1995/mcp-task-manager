"""
End-to-end tests over the MCP protocol, with an in-memory client (MCP SDK 2)
and a temporary SQLite database.
"""
import json

import pytest
from mcp.client import Client

import server.server as server_module
from server.database import DatabaseManager


@pytest.fixture
def mcp_server(tmp_path, monkeypatch):
    db = DatabaseManager(f"sqlite:///{tmp_path / 'tasks.db'}")
    monkeypatch.setattr(server_module, "get_database_manager", lambda: db)
    return server_module.TaskManagerMCPServer().mcp


def result_data(result):
    """Return the tool result as a dict (structured content or JSON text)."""
    assert not result.is_error, result
    if result.structured_content:
        data = result.structured_content
        return data.get("result", data)
    return json.loads(result.content[0].text)


async def test_server_identity_and_tools(mcp_server):
    async with Client(mcp_server) as client:
        assert client.server_info.name == "Task Manager MCP Server"
        names = {tool.name for tool in (await client.list_tools()).tools}
    assert {"create_project", "list_projects", "create_task"} <= names


async def test_create_and_list_project(mcp_server):
    async with Client(mcp_server) as client:
        created = result_data(
            await client.call_tool("create_project", {"name": "Site danse", "description": "Refonte"})
        )
        assert created.get("success") is True, created

        listed = result_data(await client.call_tool("list_projects", {}))
    assert "Site danse" in json.dumps(listed, ensure_ascii=False)
