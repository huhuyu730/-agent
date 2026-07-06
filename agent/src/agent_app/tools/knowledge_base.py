from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .base import Tool, ToolContext


class KnowledgeBaseTool(Tool):
    name = "kb_search"

    def __init__(self, data_path: str | Path) -> None:
        self.data_path = Path(data_path)
        self.data = json.loads(self.data_path.read_text(encoding="utf-8"))

    def run(self, context: ToolContext) -> dict[str, Any]:
        query = context.query
        products = self.data["products"]
        faq = self.data["faq"]

        matched = []
        for product in products:
            if any(k in query for k in [product["type"], product["name"][:2], "保险", "车险", "重疾"]):
                matched.append(product)

        faq_answer = None
        for q, a in faq.items():
            if q in query:
                faq_answer = {"question": q, "answer": a}
                break

        return {
            "matched_products": matched,
            "faq_answer": faq_answer,
            "sources": ["knowledge_base.json"]
        }

