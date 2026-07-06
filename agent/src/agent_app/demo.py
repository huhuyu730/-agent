from __future__ import annotations

import sys

from .agent import InsuranceAgent


def run_demo() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    agent = InsuranceAgent()
    examples = [
        "30岁男性，想算30万保额的重疾险保费",
        "这个产品退保多久到账",
        "我要转人工",
    ]
    for idx, text in enumerate(examples, 1):
        result = agent.chat("demo-session", text)
        print(f"Case {idx}: {text}")
        print(result.answer)
        print("route:", " -> ".join(result.route))
        print()


if __name__ == "__main__":  # pragma: no cover
    run_demo()
