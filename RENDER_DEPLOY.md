# 🚀 Render.com 部署指南

## 📋 准备工作

1. **注册Render账号**
   - 访问：https://render.com/
   - 使用GitHub账号登录（推荐）

2. **上传代码到GitHub**
   - 创建新的GitHub仓库
   - 上传整个项目文件夹

---

## 🌐 部署步骤

### 1️⃣ 创建新服务

1. 登录 Render Dashboard
2. 点击 **"New +"** → 选择 **"Web Service"**
3. 连接你的GitHub仓库
4. 选择刚才上传的仓库

### 2️⃣ 配置服务

**基本设置：**
- **Name**: `tradingview-binance-bot`
- **Region**: 选择 **Singapore** (离中国近) 或 **Oregon/Ohio** (离美国近)
- **Branch**: `main`
- **Runtime**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python spot_webhook_server.py`

### 3️⃣ 配置环境变量

点击 **"Advanced"** → **"Add Environment Variable"**，添加以下变量：

```bash
# ✅ 必须配置的变量
BINANCE_API_KEY=u3xaV0VyqsO2WyzPbuySf5rxlyj9hBNWUOUSCdjYA988pzDrCJPJkIytFJg1D7DA
BINANCE_API_SECRET=8e1zCNMmHJ8Sj3oGCE4H6smlSiIIJJbWjsSIDX8ux7KAw22MnIHbKZR89blsptXx

# ⚙️ 可选配置
ENVIRONMENT=testnet
CONTRACT_TYPE=spot
PROXY_ENABLED=false
WEBHOOK_SECRET=your_webhook_secret_here
```

**⚠️ 注意：** 
- API密钥要用客户自己的！
- 不要把 `.env` 文件上传到GitHub（已在 .gitignore）

### 4️⃣ 选择套餐

- **Free Plan**: 免费（推荐测试用）
  - 750小时/月免费
  - 足够个人使用
  - 15分钟无请求会休眠（收到请求会自动唤醒）

- **Paid Plan**: $7/月
  - 永不休眠
  - 更快速度
  - 适合生产环境

### 5️⃣ 部署

点击 **"Create Web Service"**

等待部署（约2-3分钟）...

---

## ✅ 部署成功！

部署完成后，Render会给你一个URL：

```
https://tradingview-binance-bot-xxxx.onrender.com
```

**Webhook地址：**
```
https://tradingview-binance-bot-xxxx.onrender.com/webhook
```

**状态页面：**
```
https://tradingview-binance-bot-xxxx.onrender.com/status
```

---

## 🧪 测试部署

### 1. 检查服务状态

访问：`https://你的域名.onrender.com/status`

应该返回JSON：
```json
{
  "status": "running",
  "config": {...},
  "account": {
    "total_balance": 10000.0,
    "available_balance": 10000.0
  }
}
```

### 2. 测试Webhook

使用Postman或curl：

```bash
curl -X POST https://你的域名.onrender.com/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "secret": "your_webhook_secret_here",
    "action": "BUY",
    "symbol": "BTCUSDT",
    "quantity": 0.001
  }'
```

---

## 📊 TradingView配置

1. 打开你的Pine Script策略
2. 创建Alert
3. **Webhook URL** 填写：
   ```
   https://你的域名.onrender.com/webhook
   ```

4. **Message** 填写：
   ```json
   {
     "secret": "your_webhook_secret_here",
     "action": "{{strategy.order.action}}",
     "symbol": "{{ticker}}",
     "quantity": {{strategy.order.contracts}}
   }
   ```

---

## 🔍 查看日志

在Render Dashboard：
1. 点击你的服务
2. 点击 **"Logs"** 标签
3. 实时查看运行日志

---

## ⚙️ 更新部署

代码更新后：
1. Push到GitHub
2. Render会自动重新部署
3. 或者手动点击 **"Manual Deploy"** → **"Deploy latest commit"**

---

## ⚠️ 注意事项

### 关于免费套餐

- ✅ 完全免费，无需信用卡
- ⚠️ 15分钟无请求会休眠
- 💡 第一个请求会唤醒（可能延迟30秒）
- 🎯 适合测试和低频交易

### 关于代理

- ❌ Render服务器在海外，**不需要代理**
- ✅ 直接连接 testnet.binance.vision
- 🔧 确保 `PROXY_ENABLED=false`

### 安全建议

- 🔒 不要把API密钥硬编码到代码
- 🔒 使用Render的环境变量
- 🔒 不要把 `.env` 文件上传到GitHub
- 🔒 给每个客户创建独立的部署

---

## 🆘 常见问题

### 1. 部署失败？

检查：
- `requirements.txt` 是否存在
- Python版本是否兼容
- 查看 Logs 获取错误信息

### 2. API连接失败？

检查：
- 环境变量是否正确设置
- API密钥是否有效
- `PROXY_ENABLED=false`（Render在海外不需要代理）

### 3. 服务休眠了？

免费套餐特性：
- 15分钟无请求会休眠
- 收到请求会在30秒内唤醒
- 升级到付费套餐解决

---

## 💰 费用估算

| 套餐 | 价格 | 特点 |
|------|------|------|
| Free | $0 | 750小时/月，会休眠 |
| Starter | $7/月 | 永不休眠 |
| Standard | $25/月 | 更高性能 |

**推荐：** 
- 测试阶段用 Free
- 生产环境用 Starter ($7/月)

---

## 📞 技术支持

如遇问题：
1. 查看Render官方文档：https://render.com/docs
2. 查看服务日志找错误
3. 联系开发者

---

🎉 **部署完成！现在你的交易机器人可以7x24小时运行了！**
