from __future__ import annotations

from dataclasses import asdict

from .agent import InsuranceAgent


def create_app():
    try:
        from fastapi import Body, FastAPI
        from fastapi.responses import HTMLResponse, JSONResponse
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError(
            "FastAPI is not installed. Run `python -m pip install fastapi uvicorn` first."
        ) from exc

    app = FastAPI(title="Insurance Agent Demo", version="0.1.0")
    agent = InsuranceAgent()

    @app.get("/", response_class=HTMLResponse)
    def index() -> str:
        return _build_homepage()

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/api/chat/json")
    def chat_json(payload: dict[str, str] = Body(...)) -> JSONResponse:
        session_id = str(payload.get("session_id", "web-session") or "web-session")
        message = str(payload.get("message", "") or "")
        result = agent.chat(session_id=session_id, user_input=message)
        return JSONResponse(
            {
                "session_id": session_id,
                "message": message,
                "intent": result.intent,
                "answer": result.answer,
                "route": result.route,
                "tool_trace": [asdict(item) for item in result.tool_trace],
            }
        )

    return app


def _build_homepage() -> str:
    return """
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Insurance Agent Demo</title>
  <style>
    :root {
      --bg: #0f172a;
      --panel: #111827;
      --card: #1f2937;
      --text: #e5e7eb;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --accent-2: #22c55e;
      --border: rgba(148, 163, 184, 0.18);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", "Microsoft YaHei", sans-serif;
      background:
        radial-gradient(circle at top left, rgba(56, 189, 248, 0.18), transparent 28%),
        radial-gradient(circle at top right, rgba(34, 197, 94, 0.12), transparent 24%),
        var(--bg);
      color: var(--text);
    }
    .wrap {
      max-width: 1100px;
      margin: 0 auto;
      padding: 48px 20px 60px;
    }
    .hero {
      display: grid;
      grid-template-columns: 1.25fr 0.85fr;
      gap: 24px;
      align-items: start;
    }
    .title {
      font-size: clamp(36px, 5vw, 56px);
      line-height: 1.04;
      margin: 0 0 16px;
      letter-spacing: -0.04em;
    }
    .lead {
      color: var(--muted);
      font-size: 16px;
      line-height: 1.8;
      max-width: 720px;
      margin: 0 0 24px;
    }
    .panel {
      background: rgba(17, 24, 39, 0.78);
      border: 1px solid var(--border);
      backdrop-filter: blur(10px);
      border-radius: 18px;
      padding: 22px;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.25);
    }
    .stats {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }
    .stat {
      background: rgba(31, 41, 55, 0.9);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 14px;
    }
    .stat .k { display:block; color: var(--muted); font-size: 12px; margin-bottom: 8px; }
    .stat .v { font-size: 18px; font-weight: 700; }
    .grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 14px;
      margin-top: 22px;
    }
    .card {
      background: rgba(17, 24, 39, 0.75);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 18px;
      min-height: 156px;
    }
    .card h3 {
      margin: 0 0 10px;
      font-size: 16px;
    }
    .card p {
      margin: 0;
      color: var(--muted);
      line-height: 1.7;
      font-size: 14px;
    }
    .chatbox {
      margin-top: 22px;
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 10px;
    }
    .input {
      width: 100%;
      border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.9);
      color: var(--text);
      padding: 16px 18px;
      border-radius: 14px;
      outline: none;
      font-size: 15px;
    }
    .button {
      border: none;
      border-radius: 14px;
      background: linear-gradient(135deg, var(--accent), var(--accent-2));
      color: #042f2e;
      font-weight: 800;
      padding: 0 18px;
      cursor: pointer;
    }
    .tip {
      margin-top: 14px;
      color: var(--muted);
      font-size: 13px;
    }
    @media (max-width: 900px) {
      .hero, .grid { grid-template-columns: 1fr; }
      .chatbox { grid-template-columns: 1fr; }
      .button { height: 48px; }
    }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <div>
        <h1 class="title">Insurance Agent Demo</h1>
        <div class="chatbox">
          <input id="message" class="input" placeholder="例如：30岁男性，想算30万保额的重疾险保费" />
          <button class="button" onclick="sendChat()">发送</button>
        </div>
        <div class="tip">接口地址：POST /api/chat/json</div>
        <div id="result" class="panel" style="margin-top:16px; min-height: 120px;">
          这里会显示 Agent 返回结果。
        </div>
      </div>
      <div class="panel">
        <div class="stats">
          <div class="stat"><span class="k">工具层</span><span class="v">4 个标准工具</span></div>
          <div class="stat"><span class="k">控制层</span><span class="v">Tool Router</span></div>
          <div class="stat"><span class="k">记忆层</span><span class="v">会话 + 用户画像</span></div>
          <div class="stat"><span class="k">反馈层</span><span class="v">埋点 + 兜底</span></div>
        </div>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h3>工具定义</h3>
        <p>知识库检索、保费计算、合规校验、人工转接，统一输入输出协议，便于后续扩展。</p>
      </div>
      <div class="card">
        <h3>控制策略</h3>
        <p>根据用户意图路由到不同执行路径，支持分步执行和失败降级，避免只会单轮回答。</p>
      </div>
      <div class="card">
        <h3>决策逻辑</h3>
        <p>将复杂需求拆成查产品、算费率、做合规的多步任务，提升复杂问题处理能力。</p>
      </div>
      <div class="card">
        <h3>监控反馈</h3>
        <p>记录调用耗时、工具链路和异常，便于复盘优化，也方便面试时讲工程闭环。</p>
      </div>
    </div>
  </div>
  <script>
    async function sendChat() {
      const result = document.getElementById("result");
      const message = document.getElementById("message").value;
      result.innerHTML = "正在思考中...";
      try {
        const response = await fetch("/api/chat/json", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ session_id: "web-session", message }),
        });
        const data = await response.json();
        if (!response.ok) {
          throw new Error(data.detail ? JSON.stringify(data.detail) : "请求失败");
        }
        result.innerHTML = `
          <div><b>Intent:</b> ${data.intent}</div>
          <div style="margin-top:8px"><b>Route:</b> ${data.route.join(" -> ")}</div>
          <div style="margin-top:8px"><b>Answer:</b> ${data.answer}</div>
        `;
      } catch (error) {
        result.innerHTML = `<div style="color:#fca5a5"><b>出错了：</b>${error.message}</div>`;
      }
    }

    document.getElementById("message").addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        event.preventDefault();
        sendChat();
      }
    });
  </script>
</body>
</html>
"""


app = create_app()
