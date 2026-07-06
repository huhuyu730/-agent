# Insurance Agent Demo

面向保险销售场景的 Agent 项目，围绕工具定义、控制策略、决策逻辑和监控反馈构建工程闭环，解决人工客服响应慢、保费计算易出错、合规风险高、多轮任务拆解难等问题。

## 项目亮点

- 工具层：知识库检索、保费计算、合规审查、转人工兜底
- 控制层：Tool Router 路由，支持多步任务执行
- 决策层：意图识别、任务拆解、结果仲裁
- 反馈层：调用链埋点、耗时记录、异常兜底

## 在线演示

本地启动后访问：

```text
http://127.0.0.1:8000
```

## 目录结构

- `agent/`：Agent 核心代码和网页演示
- `build_modified_resume.py`：生成简历版 PDF 的脚本

## 运行方式

进入 `agent` 目录后执行：

```bash
python -m pip install -r requirements.txt
uvicorn agent_app.web:app --port 8000
```

或者运行命令行 Demo：

```bash
python -m agent_app.demo
```
