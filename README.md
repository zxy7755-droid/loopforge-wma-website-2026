# LoopForge × WMA 全栈网站演示仓库

用于「网站开发 SOP」：前端与后端两个开发节点由 WorkBuddy Managed Agents（WMA）
云沙箱完成，需求接入、澄清、PRD、联调测试、构建、交付与签收都在开发机执行。

- `frontend/`：静态前端（index.html / app.js / style.css）
- `backend/`：Python 标准库后端（server.py / test_server.py）
- 初始版本故意留了缺口：`GET /api/health` 未返回 `{"status":"ok"}`，前端也没有检查按钮

本地验证：`cd backend && python3 test_server.py`，通过时输出 `all backend tests passed`。
