# ⚠️ demo.binance.com 不能用于API

## 问题说明

您在 `demo.binance.com` 创建的API密钥**只能用于网页模拟**，不能调用API！

## ✅ 正确的期货测试网

访问: **https://testnet.binancefuture.com/**

### 注册步骤

1. 打开 https://testnet.binancefuture.com/
2. 如果页面显示英文,右上角切换语言
3. 注册账户(邮箱注册,无需KYC)
4. 登录后自动获得测试资金

### 生成API密钥

1. 点击右上角头像
2. 选择 "API Management" 或 "API管理"
3. 点击 "Create API"
4. 权限设置:
   ```
   ☑️ Enable Reading
   ☑️ Enable Futures
   ```
5. 复制 API Key 和 Secret Key

### 重要提示

- ✅ testnet.binancefuture.com = 真正的API测试网
- ❌ demo.binance.com = 仅网页模拟,不支持API
- 测试网完全免费,无风险

### 配置文件

获取测试网密钥后,更新 `.env`:

```env
BINANCE_API_KEY=从testnet.binancefuture.com获取
BINANCE_API_SECRET=从testnet.binancefuture.com获取
ENVIRONMENT=testnet
CONTRACT_TYPE=usds-futures
```

### 验证

```powershell
python find_endpoint.py
```

应该显示:
```
✅ 找到有效的API端点
💰 期货账户余额: 10000 USDT
```

---

## 📊 三个平台对比

| 平台 | 用途 | API支持 | 您需要吗? |
|------|------|---------|----------|
| demo.binance.com | 网页模拟 | ❌ 不支持 | ❌ 不需要 |
| testnet.binancefuture.com | API测试网 | ✅ 支持 | ✅ **这个!** |
| www.binance.com | 真实交易 | ✅ 支持 | ⚠️ 真实资金 |

---

**下一步**: 访问 https://testnet.binancefuture.com/ 注册真正的测试网账户
