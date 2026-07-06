from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from .models import SessionState


class MemoryStore:
    def __init__(self, memory_dir: str | Path = "memory") -> None:
        self.memory_dir = Path(memory_dir)
        self.memory_dir.mkdir(parents=True, exist_ok=True)

    def load(self, session_id: str) -> SessionState:
        path = self.memory_dir / f"{session_id}.json"
        if not path.exists():
            return SessionState(session_id=session_id)

        import json

        data = json.loads(path.read_text(encoding="utf-8"))
        state = SessionState(session_id=session_id)
        state.history = data.get("history", [])
        state.memory = data.get("memory", {})
        profile = data.get("profile", {})
        state.profile.name = profile.get("name", "unknown")
        state.profile.age = profile.get("age")
        state.profile.gender = profile.get("gender")
        state.profile.city = profile.get("city")
        state.profile.interests = profile.get("interests", [])
        return state

    def save(self, state: SessionState) -> None:
        import json

        path = self.memory_dir / f"{state.session_id}.json"
        payload = {
            "session_id": state.session_id,
            "history": state.history[-20:],
            "memory": state.memory,
            "profile": asdict(state.profile),
        }
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

