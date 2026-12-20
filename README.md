# 一字触机 · GLYPH ORACLE (Production v3)

双市场（国内版 `¥` + 海外版 `Global $`）移动端手写泥金毛笔测字与书写微动作神经投射 Web 应用。
**零第三方 Python 依赖**（纯 Python 3 标准库 + SQLite WAL），开箱即部署。

## 核心架构
- `server.py` — 生产级多线程 HTTP 服务（MiniMax 多池容灾切换、防刷限流、付费墙服务端加密保护、Webhook 回调、`/admin` 漏斗中台）
- `knowledge_base.py` — 古籍测字心法（《测字秘牒》《字触》《中国古代测字术》）× 书写运动神经学（Bender-Gestalt 空间投射 + ACC 冲突抑制）引擎
- `storage.py` — SQLite 持久化存档（`?r=<id>` 永久短链恢复、三次卡/周卡权益扣减、兑换码核销、全漏斗埋点）
- `payments.py` — 双市场收款网关适配（海外 Stripe / Creem / Lemon Squeezy；国内 虎皮椒微信支付 / 自动发卡口令码）
- `qr_mini.py` — 零依赖 ISO/IEC 18004 二维码矩阵引擎（用于黑金灵签卡扫码裂变回流 `?ref=<id>`）
- `static/` — 动态星盘封面、烟熏毛玻璃书案、19 毫狼毫泥金毛笔引擎、黑金灵签卡生成与 `/admin` 创始人看板

## 本地运行
```bash
cp .env.example .env
# 填入 LLM_API_KEY
python3 server.py
```

## 云端一键部署（Railway / Render / Fly.io）
仓库已内置 `Dockerfile`、`railway.toml`、`render.yaml` 与 `fly.toml`：
1. 推送至私有 GitHub 仓库
2. 在 Railway 或 Render 选择 **Deploy from GitHub repo**，挂载持久化卷 `/data`
3. 在环境变量填入 `LLM_API_KEY`、`PUBLIC_BASE_URL`、`PAYMENT_MODE=live` 与你的收款密钥即可上线收款
