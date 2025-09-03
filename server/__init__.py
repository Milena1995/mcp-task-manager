"""
MCP Task Manager

A comprehensive task management MCP server with hierarchical project organization.
Manage projects, roadmaps, releases, tasks, and subtasks with local SQLite database storage.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from .server import TaskManagerMCPServer

__all__ = ["TaskManagerMCPServer"]
