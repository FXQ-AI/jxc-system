# 轻量化进销存管理系统

基于 Flask + SQLite + Jinja2 + Bootstrap 5 的小微企业进销存管理系统。

## 功能特性

- **仪表盘**：今日/本月数据概览、库存预警、授权码到期提醒
- **产品管理**：CRUD、分类管理、停用/启用
- **采购管理**：采购入库、自动更新库存、出库流水
- **销售管理**：销售出库、自动分配授权码、库存不足警告
- **库存查询**：总览、三色预警、出入库流水
- **授权码管理**：添加、批量导入、分配、激活、作废

## 技术栈

- 后端：Flask 3.0
- 数据库：SQLite (SQLAlchemy ORM)
- 前端：Bootstrap 5 + Jinja2
- 认证：Flask-Login + Flask-WTF

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
python init_db.py
```

### 3. 启动服务

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

或者直接运行：
```bash
python app.py
```

### 4. 访问系统

打开浏览器访问：http://127.0.0.1:5000

**默认账号：**
- 用户名：admin
- 密码：admin123

## 项目结构

```
jxc_system/
├── app.py              # 应用入口
├── config.py           # 配置文件
├── init_db.py          # 数据库初始化
├── requirements.txt    # 依赖列表
├── models/             # 数据模型
│   ├── user.py         # 用户模型
│   ├── product.py      # 产品模型
│   ├── purchase.py     # 采购单模型
│   ├── sale.py         # 销售单模型
│   ├── license.py      # 授权码模型
│   └── stock_log.py    # 库存日志模型
├── routes/             # 路由模块
│   ├── auth.py         # 登录认证
│   ├── dashboard.py   # 仪表盘
│   ├── product.py      # 产品管理
│   ├── purchase.py     # 采购管理
│   ├── sale.py         # 销售管理
│   ├── stock.py        # 库存查询
│   └── license.py      # 授权码管理
├── templates/          # Jinja2模板
└── static/            # 静态资源
```

## 业务规则

### 编号生成规则
- 产品：SP-YYYYMMDD-001
- 采购单：CG-YYYYMMDD-001
- 销售单：XS-YYYYMMDD-001

### 库存预警
- 红色（紧缺）：库存 < 0
- 黄色（预警）：0 ≤ 库存 ≤ 最低库存
- 绿色（正常）：库存 > 最低库存

### 授权码状态
- 未使用 → 已分配 → 已激活 → 已到期
- 任何状态都可以被作废

### 关键业务逻辑
1. **采购入库**：保存时自动增加库存
2. **销售出库**：保存时自动扣减库存，自动分配授权码
3. **作废采购单**：自动回退库存
4. **作废销售单**：自动回退库存，释放授权码

## 安全特性

- SQL注入防护：SQLAlchemy参数化查询
- XSS防护：Jinja2自动转义
- CSRF防护：Flask-WTF
- 密码存储：Werkzeug安全哈希

## 配色方案

采用温和的蓝灰配色：
- 主色：#5B7B9A（柔和蓝灰）
- 深色：#3D5A73（导航栏）
- 浅色：#A8C4D8（hover状态）
- 背景：#F5F6FA（页面背景）
- 成功：#6B9E78（柔和绿）
- 警告：#D4A853（柔和黄）
- 危险：#C76B6B（柔和红）

## 许可证

MIT License
