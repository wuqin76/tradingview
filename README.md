# 🚀 TradingView Binance Futures Bot V2

使用**币安官方Python SDK**的自动化交易系统,支持所有合约类型。

## ✨ 特点

- ✅ **官方SDK**: 使用 `binance-connector-python` 官方库
- ✅ **全合约支持**: USDT本位 + 币本位合约
- ✅ **测试网/正式网**: 一键切换环境
- ✅ **代理支持**: 内置HTTP/HTTPS代理
- ✅ **安全可靠**: Webhook密钥验证
- ✅ **简单配置**: 使用 `.env` 文件管理

## 📋 系统要求

- Python 3.8+
- 币安账户
- TradingView账户(Pro或更高)

## 🔧 快速开始

### 1. 安装依赖

```powershell
cd C:\tradingview-binance-bot-v2
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env`:

```powershell
copy .env.example .env
```

编辑 `.env` 文件:

```env
# 🔑 从测试网获取API密钥
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here

# 🌐 使用测试网(推荐先测试)
ENVIRONMENT=testnet

# 🌍 如需代理
PROXY_ENABLED=true
PROXY_HOST=127.0.0.1
PROXY_PORT=7890

# 📊 交易参数
CONTRACT_TYPE=usds-futures
LEVERAGE=5
POSITION_SIDE=BOTH
MARGIN_TYPE=CROSSED
```

### 3. 测试连接

```powershell
python binance_client.py
```

应该看到:
```
✅ 配置验证通过
✅ API连接测试成功
✅ 账户信息获取成功
   总余额: 10000.0 USDT
```

### 4. 启动Webhook服务器

```powershell
python webhook_server.py
```

### 5. 配置TradingView

在TradingView策略中使用以下JSON格式:

```javascript
// Pine Script Alert
alert_message = str.tostring({
    "secret": "your_webhook_secret_here",
    "action": "{{strategy.order.action}}",
    "symbol": "{{ticker}}",
    "quantity": "{{strategy.order.contracts}}",
    "price": "{{close}}",
    "timestamp": "{{timenow}}"
})

alertcondition(condition, "Signal", alert_message)
```

Webhook URL: `http://YOUR_SERVER_IP:5000/webhook`

## 🔑 获取API密钥

### USDT本位合约测试网

1. 访问: https://testnet.binance.vision/
2. 使用GitHub登录
3. 生成API密钥
4. 免费获得 10,000 USDT 测试金

### 币本位合约测试网

1. 访问: https://testnet.binancefuture.com/
2. 注册账户
3. 生成API密钥
4. 获得测试资金

### 正式网

1. 访问: https://www.binance.com/zh-CN/my/settings/api-management
2. 创建API密钥
3. 设置权限: ☑️ Enable Reading, ☑️ Enable Futures
4. **⚠️ 谨慎操作,涉及真实资金!**

## 📊 支持的合约类型

### USDT本位合约 (usds-futures)

- 交易对: BTCUSDT, ETHUSDT 等
- 结算: USDT
- 测试网: https://testnet.binance.vision/
- 正式网: https://fapi.binance.com

### 币本位合约 (coin-futures)

- 交易对: BTCUSD_PERP, ETHUSD_PERP 等
- 结算: BTC, ETH 等
- 测试网: https://testnet.binancefuture.com/
- 正式网: https://dapi.binance.com

## 🔄 环境切换

### 使用测试网(推荐)

```env
ENVIRONMENT=testnet
CONTRACT_TYPE=usds-futures
```

### 使用正式网

```env
ENVIRONMENT=production
CONTRACT_TYPE=usds-futures
```

⚠️ **警告**: 正式网涉及真实资金,请确保策略经过充分测试!

## 🌍 代理配置

如果需要通过代理访问币安:

```env
PROXY_ENABLED=true
PROXY_HOST=127.0.0.1
PROXY_PORT=7890
```

## 📝 TradingView Webhook 格式

```json
{
    "secret": "your_webhook_secret_here",
    "action": "BUY",
    "symbol": "BTCUSDT",
    "quantity": "0.001",
    "price": "87663.4",
    "timestamp": "2026-01-01T00:00:00Z"
}
```

支持的动作:
- `BUY`: 开多/加仓
- `SELL`: 开空/加仓
- `CLOSE`: 平掉所有持仓

## 🔍 API端点

```powershell
# 查看系统状态
curl http://localhost:5000/status

# 发送测试信号
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "secret": "your_webhook_secret_here",
    "action": "BUY",
    "symbol": "BTCUSDT",
    "quantity": "0.001"
  }'
```

## 🛡️ 安全建议

1. ✅ **先用测试网**: 充分测试后再用正式网
2. ✅ **设置止损**: 在策略中加入止损逻辑
3. ✅ **限制权限**: API密钥只启用 "Enable Reading" 和 "Enable Futures"
4. ✅ **IP白名单**: 在币安设置API密钥IP白名单
5. ✅ **强密钥**: 使用复杂的Webhook密钥

## 📚 文档链接

- 币安官方SDK: https://github.com/binance/binance-connector-python
- USDT合约API文档: https://developers.binance.com/docs/derivatives/usds-margined-futures
- 币本位合约API文档: https://developers.binance.com/docs/derivatives/coin-margined-futures
- TradingView Webhook: https://www.tradingview.com/support/solutions/43000529348

## ❓ 常见问题

### Q: 401 Unauthorized 错误?

A: 检查:
1. API密钥是否正确
2. 环境(testnet/production)是否匹配
3. 合约类型是否正确
4. 是否启用了期货权限

### Q: 测试网API密钥从哪里获取?

A: 
- USDT合约: https://testnet.binance.vision/
- 币本位合约: https://testnet.binancefuture.com/

### Q: 代理不工作?

A: 检查:
1. `PROXY_ENABLED=true`
2. 代理软件是否运行
3. 端口是否正确(默认7890)

### Q: Webhook没有触发?

A: 检查:
1. 服务器是否运行
2. Webhook URL是否正确
3. Webhook密钥是否匹配
4. TradingView Alert是否激活

## 📄 许可证

MIT License

---

**⚠️ 风险提示**: 数字货币交易有风险,投资需谨慎。请确保充分理解市场风险和系统运作方式。建议先在测试网充分测试后再使用正式网。
