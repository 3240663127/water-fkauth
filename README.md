## 发卡与授权一体化系统（Flask）

一个使用 Python + Flask 构建的发卡系统与授权系统一体化网站。前台提供用户注册/登录、商品与等级购买、订单与卡密交付；后台提供管理员登录、商品与库存管理、用户与等级管理、授权策略、网站配置、风控审计等能力。

### 功能特性
- **前台功能**
  - 用户注册、登录、找回密码、两步验证（可选）
  - 商品浏览、搜索、下单购买（支持卡密/授权码类与虚拟服务类）
  - 等级会员购买与续费，等级绑定权限/折扣/配额
  - 订单支付（支持多渠道，可插拔支付网关）
  - 订单查询、下载卡密/授权码、发票信息（可选）
  - 个人资料、收件邮箱与安全设置、授权绑定管理
- **后台功能**
  - 管理员登录（RBAC 角色权限）
  - 商品管理（类目、SKU、库存/卡池、上下架、定价与折扣）
  - 订单管理（查询、退款、补发、异常处理）
  - 用户与等级管理（等级策略、折扣、配额、有效期）
  - 授权管理（授权码/设备绑定、有效期、黑名单/白名单）
  - 网站配置（站点信息、支付密钥、通知渠道、风控阈值）
  - 审计与日志（登录日志、操作审计、风控命中）
  - 卡密生成器（规则模板、批量生成、导入/导出、去重、离线生成文件导入、加密存储）
- **系统特性**
  - 模块化架构：发卡、授权、支付、风控均为独立服务层
  - 插件式支付：支持多支付渠道（示例：支付宝、微信、Stripe）
  - 异步任务与通知（邮件/Webhook）
  - Alembic 数据库迁移、基于 JWT 的 API 认证
  - 时间型商品：支持天卡/周卡/月卡/自定义时长；支持重绑扣时策略（首次绑定免费）

### 技术栈
- 后端：Python 3.11+, Flask, Flask-Login / Flask-JWT-Extended, SQLAlchemy, Flask-Migrate
- 数据库：PostgreSQL 或 MySQL（默认 PostgreSQL）
- 缓存/队列：Redis（可选）
- 前端：Server-rendered（Jinja2）或单页应用（可选 React/Vue，后续计划）
- 其他：Alembic 迁移、pytest、mypy、ruff/flake8、black

### 目录结构（建议）
```text
fk-auth/
  app/
    __init__.py
    config.py
    extensions.py              # db, cache, login_manager, jwt, migrate
    models/                    # 数据模型
      __init__.py
      user.py
      role.py
      product.py
      sku.py
      order.py
      license_key.py
      authz.py                 # 授权/设备绑定
      invoice.py
      site_setting.py
      audit_log.py
      coupon.py
    services/                  # 业务服务层
      __init__.py
      payments/
        base.py
        alipay.py
        wechat.py
        stripe.py
      cards.py                 # 发卡/卡池管理
      orders.py
      users.py
      memberships.py           # 等级/会员
      licenses.py              # 授权逻辑
      notifications.py         # 邮件/Webhook
      risk_control.py          # 风控策略
    blueprints/
      frontend/                # 前台视图
        __init__.py
        views.py
      admin/                   # 后台视图
        __init__.py
        views.py
      api/                     # RESTful API
        __init__.py
        v1/
          auth.py
          products.py
          orders.py
          licenses.py
          users.py
    templates/
      frontend/
      admin/
      shared/
    static/
      css/
      js/
      img/
  migrations/                  # Alembic 迁移
  tests/
  .env.example
  requirements.txt
  README.md
  plan.md
  wsgi.py
```

### 环境要求
- Python 3.11+
- PostgreSQL 13+（或 MySQL 8+）
- Redis 6+（可选）

### 快速开始
1) 克隆并进入项目目录
```bash
git clone <your-repo-url> fk-auth && cd fk-auth
```

2) 创建虚拟环境并安装依赖
```bash
python -m venv .venv
./.venv/Scripts/activate  # Windows PowerShell
pip install -r requirements.txt
```

3) 配置环境变量（复制示例）
```bash
cp .env.example .env
```

`.env.example`（示例）：
```env
FLASK_ENV=development
SECRET_KEY=change_this_in_prod
DATABASE_URL=postgresql+psycopg://user:pass@127.0.0.1:5432/fkauth
REDIS_URL=redis://127.0.0.1:6379/0
JWT_SECRET=change_this_in_prod
PAYMENT_PROVIDER=mock
ALIPAY_APP_ID=
ALIPAY_PRIVATE_KEY=
WECHAT_MCH_ID=
WECHAT_API_KEY=
STRIPE_API_KEY=
SITE_NAME=FK-Auth
SITE_BASE_URL=http://127.0.0.1:5000
MAIL_SENDER=
MAIL_SMTP_URL=
```

4) 初始化数据库
```bash
flask db init
flask db migrate -m "init"
flask db upgrade
```

5) 运行开发服务器
```bash
flask run --host 0.0.0.0 --port 5000
```

访问：`http://127.0.0.1:5000`

### 配置说明（关键项）
- **SECRET_KEY/JWT_SECRET**：生产环境更换为高强度随机值
- **DATABASE_URL**：推荐 PostgreSQL；生产使用受管数据库与连接池
- **PAYMENT_PROVIDER**：`mock|alipay|wechat|stripe` 等
- **SITE_BASE_URL**：用于生成回调与通知链接
- **MAIL_SMTP_URL**：邮件通知通道（可选）
- **LICENSE_FIRST_BIND_FREE**：首次绑定是否免费（默认 true）
- **LICENSE_REBIND_DEDUCT_MINUTES**：每次重绑扣减的时长（分钟，支持 0）
- **DEFAULT_DURATION_UNIT/VALUE**：SKU 默认时长配置（若未指定）

### 数据库设计（概要）
- **users**：用户、邮箱、密码哈希、等级、状态、2FA
- **roles/levels**：角色与等级策略（折扣、限购、配额、有效期）
- **products**：商品、类目、描述、展示配置
- **skus**：SKU、价格、库存策略、是否发卡型；时间型字段（`duration_value` + `duration_unit`=day|week|month|custom_minutes）
- **card_pools**：卡池/卡密库存（密文存储），卡密生成任务与去重索引
- **orders**：订单、状态、支付渠道、金额、回调参数
- **order_items**：订单项与SKU快照
- **licenses**：授权码、绑定资源/设备指纹、过期时间、启用状态、绑定计数
- **license_bindings**：授权绑定历史（设备码、时间、IP、是否首次免费）
- **license_policies**：授权策略（首次绑定免费、重绑扣时长`rebind_deduct_minutes`、重绑冷却时间等）
- **coupons**：优惠券、折扣、适用范围、有效期
- **site_settings**：站点配置键值
- **audit_logs/login_logs**：审计与登录日志

### API 概览（v1 草案）
- `POST /api/v1/auth/register|login|logout|refresh`
- `GET /api/v1/products`，`GET /api/v1/products/:id`
- `POST /api/v1/orders`（创建订单），`GET /api/v1/orders/:id`
- `POST /api/v1/payments/:provider/create`，`POST /api/v1/payments/:provider/notify`
- `GET /api/v1/licenses/me`，`POST /api/v1/licenses/activate|validate|rebind`
- 管理端：`/api/v1/admin/*`（需要管理员 JWT 或会话）

### 授权 API 对接（软件端）
- **激活绑定**：`POST /api/v1/licenses/activate`
  - 请求：`license_key`、`device_code`、可选 `order_no`
  - 行为：首次绑定免费；保存 `device_code` 到授权与关联订单；设置到期时间（依据 SKU 时长）
  - 响应：`license_id`、`expires_at`、`bound_device`、`first_bind_free`
- **校验/心跳**：`POST /api/v1/licenses/validate`
  - 请求：`license_key`、`device_code`
  - 响应：`valid`、`expires_at`、`remaining_minutes`、`reason`
- **重绑**：`POST /api/v1/licenses/rebind`
  - 请求：`license_key`、`new_device_code`
  - 行为：若非首次，按策略扣减时长（可配置分钟数）；记录审计；若余额不足返回失败
  - 响应：`ok`、`deducted_minutes`、`expires_at`

说明：所有接口需 HTTPS，支持 JWT 或签名（时间戳+HMAC）；限流防重放；服务器返回统一错误码。

### 安全与合规
- 强制 HTTPS、同源策略与 CSRF 防护（表单/Session）
- 密码哈希（Argon2/BCrypt）、登录限流、2FA（TOTP）
- 管理端 RBAC 最小权限原则、操作审计
- 支付回调签名验证、重放保护与幂等处理
- 敏感数据加密存储（卡密、授权码、支付密钥）

### 部署指引（概览）
- 使用 `gunicorn`/`uwsgi` + Nginx 反向代理
- 配置持久化存储（数据库、Redis、日志）
- 使用 `.env` 或 Secret Manager 管理密钥
- 开启健康检查、指标上报、结构化日志

### 开发与规范
- 代码风格：black + ruff/flake8，类型：mypy
- 测试：pytest（单元、集成、契约测试）
- 提交规范：Conventional Commits，PR 必须通过 CI

### 常见问题（FAQ）
- 本地支付联调：使用 `PAYMENT_PROVIDER=mock`，或在内网穿透后配置支付回调地址
- 卡密安全：卡密仅在交付时解密显示一次，之后仅可下载带脱敏版本
- 重绑策略：首次绑定免费；第二次及以后每次重绑将扣减配置的分钟数，若到期时间不足以扣减则拒绝重绑

### 许可证
本项目默认采用 MIT 许可，见仓库 `LICENSE`（如无可后续补充）。

### 路线图
详见 `plan.md`。


