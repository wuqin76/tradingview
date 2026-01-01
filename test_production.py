"""
测试正式网现货API
因为您的密钥启用了Spot & Margin Trading
"""
import requests
import hmac
import hashlib
import time
from urllib.parse import urlencode

API_KEY = "9mf1HeD7JhJVrVZjoeR1QbrERZtU9VElGXVgm6zPGrqkyRi544UVEqkpny2Ba0SC"
API_SECRET = "4ZpD6AuHYGukGsKIC4yAqd3TtYmBNy7Zs0q7OP6hSvw11jWnPLzHn01k54xQGYEN"

PROXY = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

def sign_request(params):
    query = urlencode(params)
    return hmac.new(API_SECRET.encode(), query.encode(), hashlib.sha256).hexdigest()

print("\n" + "="*60)
print("🧪 测试正式网期货API")
print("="*60)

# 尝试正式网期货端点
base_url = "https://fapi.binance.com"

# 1. Ping
print(f"\n1️⃣ Ping: {base_url}/fapi/v1/ping")
try:
    r = requests.get(f"{base_url}/fapi/v1/ping", proxies=PROXY, timeout=5)
    print(f"   ✅ 状态码: {r.status_code}")
except Exception as e:
    print(f"   ❌ 失败: {e}")

# 2. 服务器时间
print(f"\n2️⃣ 服务器时间: {base_url}/fapi/v1/time")
try:
    r = requests.get(f"{base_url}/fapi/v1/time", proxies=PROXY, timeout=5)
    print(f"   ✅ 状态码: {r.status_code}")
    if r.status_code == 200:
        print(f"   ✅ 时间: {r.json()['serverTime']}")
except Exception as e:
    print(f"   ❌ 失败: {e}")

# 3. 账户信息(需签名)
print(f"\n3️⃣ 账户信息: {base_url}/fapi/v2/account")
try:
    params = {'timestamp': int(time.time() * 1000)}
    params['signature'] = sign_request(params)
    headers = {'X-MBX-APIKEY': API_KEY}
    
    r = requests.get(f"{base_url}/fapi/v2/account", params=params, headers=headers, proxies=PROXY, timeout=5)
    print(f"   状态码: {r.status_code}")
    
    if r.status_code == 200:
        data = r.json()
        print(f"   ✅ 账户信息获取成功!")
        print(f"   💰 总余额: {data.get('totalWalletBalance')} USDT")
        print(f"   💵 可用余额: {data.get('availableBalance')} USDT")
        print("\n✅ 正式网API密钥有效!")
        print("⚠️  注意: 这是正式网,使用真实资金!")
    else:
        print(f"   ❌ 响应: {r.text}")
        
except Exception as e:
    print(f"   ❌ 失败: {e}")

print("\n" + "="*60)
print("💡 结论:")
print("如果上面测试成功,说明您的API密钥来自正式网 binance.com")
print("而不是测试网 testnet.binancefuture.com")
print("\n建议:")
print("1. 如需测试网,请访问 https://testnet.binancefuture.com/ 重新注册")
print("2. 如使用正式网,请谨慎操作(涉及真实资金)")
print("="*60)
