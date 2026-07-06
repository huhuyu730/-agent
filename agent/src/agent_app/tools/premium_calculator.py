from __future__ import annotations

import re
from typing import Any

from .base import Tool, ToolContext


class PremiumCalculatorTool(Tool):
    name = "premium_calc"

    def run(self, context: ToolContext) -> dict[str, Any]:
        state = context.state
        products = state.get("kb", {}).get("matched_products", [])
        product = products[0] if products else None
        if not product:
            return {"premium": None, "reason": "未匹配到产品"}

        age = state.get("profile", {}).get("age", 30)
        coverage = self._extract_coverage(context.query) or 300000
        rate = float(product["premium_rate"])
        age_factor = 1 + max(0, age - 30) * 0.02
        premium = round(coverage * rate * age_factor, 2)

        return {
            "product_name": product["name"],
            "coverage": coverage,
            "age": age,
            "premium": premium,
            "formula": "coverage * premium_rate * age_factor"
        }

    def _extract_coverage(self, text: str) -> int | None:
        match = re.search(r"(\d+)\s*万", text)
        if match:
            return int(match.group(1)) * 10000
        match = re.search(r"(\d+)\s*元", text)
        if match:
            return int(match.group(1))
        return None

