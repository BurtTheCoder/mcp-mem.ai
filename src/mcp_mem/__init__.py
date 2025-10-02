"""MCP server for Mem.ai API.

A production-ready Model Context Protocol (MCP) server that provides
AI assistants with access to Mem.ai's intelligent memory platform.
"""

__version__ = "0.1.0"

from .client import MemClient
from .models import (
    Collection,
    CollectionCreate,
    MemItRequest,
    Note,
    NoteCreate,
    RequestResponse,
)
from .server import mcp

__all__ = [
    "MemClient",
    "Collection",
    "CollectionCreate",
    "MemItRequest",
    "Note",
    "NoteCreate",
    "RequestResponse",
    "mcp",
]
