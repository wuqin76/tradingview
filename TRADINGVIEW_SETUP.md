# 🎯 TradingView策略配置指南

## ✅ 系统已就绪

- 💰 余额: 10,000 USDT (测试币)
- 🌐 API: testnet.binance.vision (现货)
- 🔗 服务器: 运行中，端口 5000

---

## 📝 在TradingView中配置您的策略

### 1. 修改策略Alert部分

在您的Pine Script代码最后，找到alert部分，确保格式正确：

```pinescript
if (long_condition or short_condition or close_long_condition or close_short_condition)
    alert_msg = '{"symbol":"' + syminfo.ticker + '","side":"' + side + '","quantity":' + str.tostring(qty) + '}'
    alert(alert_msg, alert.freq_once_per_bar)
```

### 2. 创建Alert

1. 在TradingView图表上点击右上角的 **闹钟图标** ⏰
2. 在弹出窗口中:
   - **Condition**: 选择您的策略名称
   - **Options**: 勾选 "Webhook URL"
   - **Webhook URL**: 输入 `http://YOUR_SERVER_IP:5000/webhook`
     - 如果本地测试: `http://localhost:5000/webhook`
     - 如果远程: `http://YOUR_IP:5000/webhook`
   - **Message**: 留空(策略会自动填充JSON)
   - **Alert name**: 随便起个名字，如 "多指标策略"

3. 点击 **Create**

### 3. 测试

回到图表，等待您的策略产生信号（绿色三角形或红色三角形）时，会自动触发webhook。

---

## 📊 Webhook JSON格式

您的策略会发送这样的JSON:

```json
{
  "symbol": "BTCUSDT",
  "side": "BUY",
  "quantity": 0.001,
  "buy_percent": 85.5,
  "sell_percent": 30.2
}
```

服务器接收后会自动在testnet.binance.vision执行交易。

---

## 🔍 查看状态

浏览器访问: http://localhost:5000/status

可以看到:
- 服务器状态
- 当前余额
- 配置信息

---

## ⚠️ 注意事项

### 交易对名称
- TradingView: `BTCUSDT` (正确)
- 不要用: `BTC/USDT` 或 `BTCUSD`

### 数量精度
- BTC: 最小0.00001
- ETH: 最小0.0001
- USDT: 最小0.01

### 测试网限制
- ✅ 完全免费
- ✅ 余额可随时重置
- ❌ 仅现货交易(无杠杆)
- ❌ 数据约每月重置一次

---

## 💡 策略说明

您的策略使用多个指标加权:
- PRC, TPO, MACD, 均线, RSI, KDJ, 布林带
- 新增: Klinger, Ultimate RSI, WaveTrend, AK MACD BB

买入分数 ≥ 80% 时开多
卖出分数 ≥ 80% 时开空
分数 ≤ 50% 时平仓

---

## 🚀 下一步

1. 在TradingView打开您的策略图表
2. 创建Alert (输入webhook URL)
3. 等待信号触发
4. 查看 http://localhost:5000/status 确认交易

**准备好了吗？** 🎯
