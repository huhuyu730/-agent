from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolResult:
    tool_name: str
    success: bool
    data: dict[str, Any] = field(default_factory=dict)
    error: str | None = None
    latency_ms: int = 0


@dataclass
class AgentResponse:
    intent: str
    answer: str
    tool_trace: list[ToolResult] = field(default_factory=list)
    route: list[str] = field(default_factory=list)


@dataclass
class UserProfile:
    name: str = "unknown"
    age: int | None = None
    gender: str | None = None
    city: str | None = None
    interests: list[str] = field(default_factory=list)


@dataclass
class SessionState:
    session_id: str
    history: list[dict[str, str]] = field(default_factory=list)
    profile: UserProfile = field(default_factory=UserProfile)
    memory: dict[str, Any] = field(default_factory=dict)

