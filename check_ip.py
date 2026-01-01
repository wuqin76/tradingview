"""
检查IP和网络连接
"""
import requests

PROXY = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

print("\n" + "="*60)
print("🌐 网络和IP检查")
print("="*60)

# 1. 检查代理IP
print("\n1️⃣ 检查您的出口IP:")
try:
    r = requests.get("https://api.ipify.org?format=json", proxies=PROXY, timeout=5)
    if r.status_code == 200:
        ip = r.json()['ip']
        print(f"   ✅ 您的IP: {ip}")
        print(f"   💡 如果API密钥设置了IP白名单,需要添加: {ip}")
except Exception as e:
    print(f"   ❌ 无法获取IP: {e}")

# 2. 测试币安连接
print("\n2️⃣ 测试币安API连接(无需密钥):")
endpoints = [
    ("testnet.binancefuture.com", "https://testnet.binancefuture.com/fapi/v1/ping"),
    ("testnet.binance.vision", "https://testnet.binance.vision/api/v3/ping"),
    ("正式网", "https://api.binance.com/api/v3/ping"),
]

for name, url in endpoints:
    try:
        r = requests.get(url, proxies=PROXY, timeout=5)
        if r.status_code == 200:
            print(f"   ✅ {name}: 连接正常")
        else:
            print(f"   ❌ {name}: 状态码 {r.status_code}")
    except Exception as e:
        print(f"   ❌ {name}: {e}")

print("\n" + "="*60)
print("💡 如果上面都正常,但API还是-2015错误:")
print("   → 很可能是IP白名单限制")
print("   → 请在API管理页面检查IP限制设置")
print("="*60)
