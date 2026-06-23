from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable


ToolHandler = Callable[[dict[str, Any]], Any]


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    schema: dict[str, Any]
    handler: ToolHandler

    def call(self, arguments: dict[str, Any]) -> Any:
        missing = [key for key in self.schema.get("required", []) if key not in arguments]
        if missing:
            raise ValueError(f"Missing required arguments for {self.name}: {missing}")
        return self.handler(arguments)


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def call(self, name: str, arguments: dict[str, Any]) -> Any:
        if name not in self._tools:
            raise KeyError(f"Unknown tool: {name}")
        return self._tools[name].call(arguments)

    def describe(self) -> str:
        return json.dumps(
            [
                {"name": tool.name, "description": tool.description, "schema": tool.schema}
                for tool in self._tools.values()
            ],
            indent=2,
        )


def demo_tools() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(
        Tool(
            name="search_docs",
            description="Search a tiny built-in knowledge base.",
            schema={"required": ["query"]},
            handler=lambda args: [
                f"Result about {args['query']}: prefer explicit state, tools, and evaluation."
            ],
        )
    )
    registry.register(
        Tool(
            name="create_task",
            description="Create a task in a pretend work tracker.",
            schema={"required": ["title"]},
            handler=lambda args: {"id": "TASK-001", "title": args["title"], "status": "created"},
        )
    )
    return registry
