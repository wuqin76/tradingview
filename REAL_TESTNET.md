# 🎯 真正可用的测试网地址

## ✅ 正确的测试网: testnet.binance.vision

访问: **https://testnet.binance.vision/**

这是币安官方的真正测试网，支持：
- ✅ 现货API
- ✅ 期货API (USDT本位)
- ✅ 完全免费
- ✅ 支持API自动化交易

## 📝 注册步骤

### 1. 访问注册页面
打开: https://testnet.binance.vision/

### 2. 注册方式
- 点击右上角 "Register" 或 "注册"
- 使用 **GitHub账号** 直接登录(推荐,最快)
- 或使用邮箱注册

### 3. 登录后获取测试资金
- 登录后会自动分配多种测试币
- 包括测试用的 BTC, ETH, USDT 等
- 完全免费,可无限使用

### 4. 生成API密钥
1. 登录后点击右上角头像
2. 选择 "API Management" 
3. 点击 "Create API"
4. 权限设置:
   ```
   ☑️ Enable Reading
   ☑️ Enable Spot & Margin Trading (现货)
   ☑️ Enable Futures (期货) ← 重要!
   ```
5. 复制 API Key 和 Secret Key

## ⚙️ 配置文件

获取密钥后更新 `.env`:

```env
BINANCE_API_KEY=从testnet.binance.vision获取
BINANCE_API_SECRET=从testnet.binance.vision获取
ENVIRONMENT=testnet
CONTRACT_TYPE=usds-futures
PROXY_ENABLED=true
PROXY_HOST=127.0.0.1
PROXY_PORT=7890
```

## 🧪 测试命令

```powershell
python find_endpoint.py
```

应该看到:
```
✅ testnet.binance.vision现货或期货测试成功
💰 余额: XXXX USDT
```

---

## ❌ 已废弃的测试网

| 地址 | 状态 | 说明 |
|------|------|------|
| demo.binance.com | ❌ 不可用 | 仅网页模拟,不支持API |
| testnet.binancefuture.com | ⚠️ 可能已关闭 | 无法注册 |

---

## 🔄 如果测试网还是不行

**方案B: 正式网小额测试**

如果您已经有 binance.com 账户:

1. 访问: https://www.binance.com/zh-CN/my/settings/api-management
2. 创建API密钥
3. 权限设置:
   ```
   ☑️ Enable Reading
   ☑️ Enable Futures
   ```
4. 配置:
   ```env
   ENVIRONMENT=production
   ```
5. ⚠️ 用**极小数量**测试(如 0.001 BTC)

---

**下一步**: 访问 https://testnet.binance.vision/ 使用GitHub登录最快！
