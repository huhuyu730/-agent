from __future__ import annotations


class ToolRouter:
    """A deterministic router that mimics an agent control policy."""

    def route(self, user_input: str) -> tuple[str, list[str]]:
        text = user_input.lower()

        if any(k in text for k in ["转人工", "人工客服", "投诉", "人工"]):
            return "handoff", ["handoff"]

        if any(k in text for k in ["保费", "报价", "保额", "算一下", "计算", "30万", "年龄"]):
            return "quote", ["kb_search", "premium_calc", "compliance_check"]

        if any(k in text for k in ["对比", "推荐", "哪个更好", "产品", "方案"]):
            return "compare", ["kb_search", "compliance_check"]

        return "faq", ["kb_search"]

