from __future__ import annotations

import sys

from .agent import InsuranceAgent


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    agent = InsuranceAgent()
    session_id = "demo-session"

    print("Insurance Agent Demo")
    print("输入 q 退出。示例：30岁男性，想算30万保额的重疾险保费")

    while True:
        user_input = input("> ").strip()
        if user_input.lower() in {"q", "quit", "exit"}:
            break

        response = agent.chat(session_id=session_id, user_input=user_input)
        print("\n[Intent]", response.intent)
        print("[Route]", " -> ".join(response.route))
        print("[Answer]", response.answer)
        print("[Trace]")
        for item in response.tool_trace:
            status = "OK" if item.success else "FAIL"
            print(f"  - {item.tool_name} [{status}] {item.latency_ms}ms")
        print()


if __name__ == "__main__":  # pragma: no cover
    main()
