# 🚀 期货测试网快速指南

## 📝 注册步骤

1. **访问**: https://testnet.binancefuture.com/
2. **注册**: 使用邮箱注册(无需KYC)
3. **生成API密钥**:
   - 点击右上角头像
   - "API Management"
   - "Create API"
   - 权限: ☑️ Enable Reading, ☑️ Enable Futures
4. **复制密钥**: 保存API Key和Secret Key

## 💰 测试资金

- 自动获得 **10,000 USDT**
- 可以随时重置余额
- 完全免费，无风险

## 🔧 配置

更新 `.env` 文件:

```env
# 期货测试网API密钥
BINANCE_API_KEY=从testnet.binancefuture.com获取
BINANCE_API_SECRET=从testnet.binancefuture.com获取

# 使用测试网
ENVIRONMENT=testnet

# 合约类型
CONTRACT_TYPE=usds-futures
```

## ⚠️ 注意

- 测试网地址: `https://testnet.binancefuture.com/`
- API端点: `https://testnet.binancefuture.com/fapi/v1/`
- 测试网数据可能每月重置一次

---

## 🔄 如果您想测试现货交易

如果您改变主意想测试现货(不是合约)，请:

1. 访问: https://testnet.binance.vision/
2. 注册并生成API密钥
3. 我会帮您配置现货交易系统
