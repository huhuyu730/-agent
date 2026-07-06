from __future__ import annotations

from typing import Any

from .base import Tool, ToolContext


class ComplianceTool(Tool):
    name = "compliance_check"

    def run(self, context: ToolContext) -> dict[str, Any]:
        kb = context.state.get("kb", {})
        products = kb.get("matched_products", [])
        if not products:
            return {"compliant": False, "reason": "无可校验产品"}

        product = products[0]
        age = context.state.get("profile", {}).get("age", 30)
        if age < product["entry_age_min"] or age > product["entry_age_max"]:
            return {
                "compliant": False,
                "reason": f"年龄不在 {product['entry_age_min']} - {product['entry_age_max']} 岁投保范围内",
            }
        return {
            "compliant": True,
            "reason": product["compliance"],
        }

