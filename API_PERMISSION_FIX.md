# 🚨 API密钥权限问题排查

## 问题诊断结果

您的API密钥测试结果:
- ✅ Ping测试成功 - 网络连接正常
- ✅ 服务器时间获取成功 - API端点有效
- ❌ 账户信息获取失败 - **错误码 -2015: Invalid API-key, IP, or permissions**

## 🔍 问题原因

**-2015错误**意味着API密钥权限不足,即使您在页面上勾选了"允许合约"。

## 💡 解决方案

### 方案1: 重新创建API密钥(推荐)

1. **删除现有API密钥**
   - 访问: https://testnet.binancefuture.com/
   - API Management → 删除当前密钥

2. **创建新的API密钥**
   - 点击"Create API"
   - 仔细检查权限设置:
     ```
     ☑️ Enable Reading        (必须)
     ☑️ Enable Futures        (必须,这是关键!)
     ☐ Enable Withdrawals     (不要勾选)
     ```
   
3. **保存新密钥**
   - 立即复制API Key和Secret Key
   - 更新到`.env`文件

### 方案2: 使用正式网(真实资金!)

如果您的API密钥来自 binance.com 正式网:

1. **确认您有期货账户**
   - 访问: https://www.binance.com/zh-CN/futures/BTCUSDT
   - 如果没有开通,需要先开通期货账户

2. **生成期货API密钥**
   - 访问: https://www.binance.com/zh-CN/my/settings/api-management
   - 创建新API密钥
   - 权限设置:
     ```
     ☑️ Enable Reading
     ☑️ Enable Futures (重要!)
     ```

3. **更新配置**
   编辑`.env`:
   ```env
   BINANCE_API_KEY=正式网的API密钥
   BINANCE_API_SECRET=正式网的Secret密钥
   ENVIRONMENT=production  # 改为production
   ```

   **⚠️ 警告**: 正式网使用真实资金,请谨慎操作!

### 方案3: 尝试币本位期货测试网

testnet.binancefuture.com主要用于**币本位期货**(COIN-M),不是USDT期货(USDS-M):

1. 在testnet.binancefuture.com创建API密钥
2. 更新配置:
   ```env
   CONTRACT_TYPE=coin-futures  # 改为币本位
   ```

## 🧪 验证步骤

创建新API密钥后,运行:
```powershell
python diagnose_api.py
```

应该看到:
```
3️⃣ 账户信息(需签名): https://testnet.binancefuture.com/fapi/v2/account
   ✅ 状态码: 200
   ✅ 账户信息获取成功!
   💰 总余额: 10000.0 USDT
```

## ❓ 常见问题

**Q: 为什么我勾选了"允许合约"还是不行?**
A: 测试网的权限设置有时会有延迟或bug。建议删除并重新创建API密钥。

**Q: 测试网一定要用testnet.binancefuture.com吗?**
A: 对于USDT合约测试,这是官方推荐的测试网。但如果一直失败,可以考虑小额在正式网测试。

**Q: 能跳过测试直接用正式网吗?**
A: **强烈不建议!** 未经测试的策略直接在正式网运行可能导致资金损失。

## 📞 下一步

选择一个方案后:
1. 更新API密钥到`.env`文件
2. 运行 `python diagnose_api.py` 验证
3. 运行 `python simple_client.py` 完整测试
4. 运行 `python webhook_server.py` 启动服务器
