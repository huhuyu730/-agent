from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from time import perf_counter
from typing import Any

from .core.memory import MemoryStore
from .core.models import AgentResponse, SessionState, ToolResult
from .core.monitoring import Monitor
from .core.router import ToolRouter
from .tools.base import ToolContext
from .tools.compliance import ComplianceTool
from .tools.handoff import HandoffTool
from .tools.knowledge_base import KnowledgeBaseTool
from .tools.premium_calculator import PremiumCalculatorTool


class InsuranceAgent:
    def __init__(self) -> None:
        base_dir = Path(__file__).resolve().parent
        self.router = ToolRouter()
        self.monitor = Monitor()
        self.memory = MemoryStore()
        self.tools = {
            "kb_search": KnowledgeBaseTool(base_dir / "data" / "knowledge_base.json"),
            "premium_calc": PremiumCalculatorTool(),
            "compliance_check": ComplianceTool(),
            "handoff": HandoffTool(),
        }

    def chat(self, session_id: str, user_input: str) -> AgentResponse:
        state = self.memory.load(session_id)
        state.history.append({"role": "user", "content": user_input})
        self._update_profile(state, user_input)

        intent, route = self.router.route(user_input)
        self.monitor.emit("route_selected", {"session_id": session_id, "intent": intent, "route": route})

        runtime_state: dict[str, Any] = {
            "profile": asdict(state.profile),
            "kb": {},
        }
        trace: list[ToolResult] = []
        last_output: dict[str, Any] = {}

        for tool_name in route:
            tool = self.tools[tool_name]
            start = perf_counter()
            try:
                if tool_name == "kb_search":
                    output = tool.run(ToolContext(query=user_input, state=runtime_state))
                    runtime_state["kb"] = output
                elif tool_name == "premium_calc":
                    output = tool.run(ToolContext(query=user_input, state=runtime_state))
                    runtime_state["premium"] = output
                elif tool_name == "compliance_check":
                    output = tool.run(ToolContext(query=user_input, state=runtime_state))
                    runtime_state["compliance"] = output
                else:
                    output = tool.run(ToolContext(query=user_input, state=runtime_state))
                elapsed = int((perf_counter() - start) * 1000)
                trace.append(ToolResult(tool_name=tool_name, success=True, data=output, latency_ms=elapsed))
                last_output = output
                self.monitor.emit("tool_success", {"tool": tool_name, "latency_ms": elapsed, "output": output})
            except Exception as exc:  # pragma: no cover
                elapsed = int((perf_counter() - start) * 1000)
                trace.append(ToolResult(tool_name=tool_name, success=False, error=str(exc), latency_ms=elapsed))
                self.monitor.emit("tool_error", {"tool": tool_name, "latency_ms": elapsed, "error": str(exc)})
                break

        answer = self._synthesize_answer(intent, runtime_state, last_output)
        state.history.append({"role": "assistant", "content": answer})
        state.memory["last_intent"] = intent
        state.memory["last_route"] = route
        self.memory.save(state)

        response = AgentResponse(intent=intent, answer=answer, tool_trace=trace, route=route)
        self.monitor.emit("response", {"session_id": session_id, "response": asdict(response)})
        return response

    def _update_profile(self, state: SessionState, text: str) -> None:
        import re

        age_match = re.search(r"(\d{2})\s*岁", text)
        if age_match:
            state.profile.age = int(age_match.group(1))
        if "男性" in text:
            state.profile.gender = "male"
        elif "女性" in text:
            state.profile.gender = "female"
        if "上海" in text:
            state.profile.city = "上海"
        if "北京" in text:
            state.profile.city = "北京"

    def _synthesize_answer(self, intent: str, runtime_state: dict[str, Any], last_output: dict[str, Any]) -> str:
        if intent == "handoff":
            return "检测到需要人工介入，已为你转接人工客服。"

        kb = runtime_state.get("kb", {})
        product = kb.get("matched_products", [{}])[0] if kb.get("matched_products") else None
        premium = runtime_state.get("premium", {})
        compliance = runtime_state.get("compliance", {})

        if intent == "quote":
            name = product["name"] if product else "目标产品"
            premium_value = premium.get("premium")
            compliance_text = compliance.get("reason", "已完成基础校验")
            if premium_value is None:
                return f"已检索到{name}，但当前无法完成报价，请补充保额或年龄信息。"
            return (
                f"已为你计算{name}的参考保费，预计为 {premium_value} 元；"
                f"合规校验结果：{compliance_text}。"
            )

        if intent == "compare":
            if product:
                return f"已匹配到产品 {product['name']}，可继续告诉我年龄、预算和保额，我会帮你细化推荐。"
            return "已为你检索相关产品，你可以继续补充预算、年龄和保障需求。"

        faq = kb.get("faq_answer")
        if faq:
            return faq["answer"]
        if product:
            return f"已找到相关产品 {product['name']}，你可以继续问保费、保障或合规要求。"
        return "我已经接收到你的问题，可以继续补充场景信息，我会帮你拆解。"
