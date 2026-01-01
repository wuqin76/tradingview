# 🔧 期货测试网完整设置指南

## 📍 第一步: 注册测试网账户

### 方式1: 邮箱注册
1. 访问 https://testnet.binancefuture.com/
2. 点击右上角 "Register"
3. 输入邮箱和密码
4. 验证邮箱

### 方式2: GitHub登录
1. 访问 https://testnet.binancefuture.com/
2. 点击 "Login with GitHub"
3. 授权访问

## 🔑 第二步: 生成API密钥

1. **进入API管理**
   - 登录后点击右上角头像
   - 选择 "API Management"

2. **创建API密钥**
   - 点击 "Create API"
   - 输入密钥名称(例如: "TradingView Bot")
   - 点击 "Confirm"

3. **设置权限**
   ```
   ☑️ Enable Reading        (必须,用于查询账户信息)
   ☑️ Enable Futures        (必须,用于期货交易)
   ☐ Enable Withdrawals     (不需要,不建议开启)
   ```

4. **保存密钥**
   - **API Key**: 复制并保存(只显示一次!)
   - **Secret Key**: 复制并保存(只显示一次!)
   
   ⚠️ **重要**: Secret Key只在创建时显示一次,请立即保存!

## 💰 第三步: 获取测试资金

测试网会自动为您的账户分配:
- **10,000 USDT** (用于USDT合约交易)
- 其他测试币种

如果余额不足,可以:
1. 在测试网页面申请重置余额
2. 等待每月自动重置

## ⚙️ 第四步: 配置本地系统

编辑 `.env` 文件:

```env
# 🔑 从testnet.binancefuture.com获取的API密钥
BINANCE_API_KEY=your_api_key_from_testnet
BINANCE_API_SECRET=your_secret_key_from_testnet

# 🌐 使用测试网
ENVIRONMENT=testnet

# 代理(如需要)
PROXY_ENABLED=true
PROXY_HOST=127.0.0.1
PROXY_PORT=7890

# 📊 交易配置
CONTRACT_TYPE=usds-futures
LEVERAGE=5
POSITION_SIDE=BOTH
MARGIN_TYPE=CROSSED

# 🔒 Webhook安全
WEBHOOK_SECRET=your_webhook_secret_here
WEBHOOK_PORT=5000
```

## 🧪 第五步: 测试连接

```powershell
cd C:\tradingview-binance-bot-v2
python binance_client.py
```

**预期输出**:
```
============================================================
📋 当前配置
============================================================
🌐 环境: testnet
📊 合约类型: usds-futures
🔗 API端点: https://testnet.binancefuture.com
🔑 API密钥: xxxxx...
⚡ 杠杆: 5x
============================================================

✅ 配置验证通过
✅ API连接测试成功
✅ 账户信息获取成功
   总余额: 10000.0 USDT
   可用余额: 10000.0 USDT
```

## 🚀 第六步: 启动Webhook服务器

```powershell
python webhook_server.py
```

## 📱 第七步: 配置TradingView

### Pine Script示例:

```pinescript
//@version=5
strategy("测试策略", overlay=true)

// 策略逻辑
longCondition = ta.crossover(ta.sma(close, 10), ta.sma(close, 20))
shortCondition = ta.crossunder(ta.sma(close, 10), ta.sma(close, 20))

if (longCondition)
    strategy.entry("做多", strategy.long)
    alert('{"secret":"your_webhook_secret_here","action":"BUY","symbol":"BTCUSDT","quantity":"0.001"}', alert.freq_once_per_bar)

if (shortCondition)
    strategy.entry("做空", strategy.short)
    alert('{"secret":"your_webhook_secret_here","action":"SELL","symbol":"BTCUSDT","quantity":"0.001"}', alert.freq_once_per_bar)
```

### 创建Alert:
1. 点击TradingView右上角的闹钟图标
2. 选择您的策略
3. **Webhook URL**: `http://YOUR_SERVER_IP:5000/webhook`
4. **Message**: (Pine Script会自动填充)
5. 点击 "Create"

## ✅ 验证清单

- [ ] 已在 https://testnet.binancefuture.com/ 注册
- [ ] 已生成API密钥(启用 Reading + Futures 权限)
- [ ] 已将API密钥保存到 `.env` 文件
- [ ] 测试连接成功(余额显示 10000 USDT)
- [ ] Webhook服务器运行中
- [ ] TradingView Alert已配置

## ❓ 常见问题

### Q: 为什么连接失败?
A: 检查:
1. API密钥是否来自 `testnet.binancefuture.com` (不是正式网!)
2. 环境配置: `ENVIRONMENT=testnet`
3. 合约类型: `CONTRACT_TYPE=usds-futures`
4. 代理是否正常工作

### Q: 测试网和正式网的API密钥通用吗?
A: **不通用!** 必须分别生成:
- 测试网: https://testnet.binancefuture.com/
- 正式网: https://www.binance.com/

### Q: 测试网数据会保留多久?
A: 测试网大约每月重置一次,所有订单和余额会清空,但API密钥会保留。

### Q: 能用正式网的API密钥测试吗?
A: **不能!** 测试网和正式网是完全独立的系统。

### Q: 测试网支持所有交易对吗?
A: 测试网支持主流交易对(如BTCUSDT, ETHUSDT),但可能不如正式网完整。

## 🎯 下一步

测试通过后,要切换到正式网:

1. 在 https://www.binance.com/ 生成正式API密钥
2. 更新 `.env`: `ENVIRONMENT=production`
3. 重新测试
4. **⚠️ 注意**: 正式网使用真实资金!

---

**📞 需要帮助?** 
- 币安测试网FAQ: https://www.binance.com/en/support/faq
- 期货API文档: https://developers.binance.com/docs/derivatives/usds-margined-futures
