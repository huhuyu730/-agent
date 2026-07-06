from __future__ import annotations

from .base import Tool, ToolContext


class HandoffTool(Tool):
    name = "handoff"

    def run(self, context: ToolContext) -> dict[str, str]:
        return {
            "message": "已为你转接人工客服，请稍等。"
        }

