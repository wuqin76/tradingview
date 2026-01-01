"""
API密钥诊断工具
检查testnet.binancefuture.com的API配置
"""
import requests
import hmac
import hashlib
import time
from urllib.parse import urlencode

# 您的API密钥
API_KEY = "9mf1HeD7JhJVrVZjoeR1QbrERZtU9VElGXVgm6zPGrqkyRi544UVEqkpny2Ba0SC"
API_SECRET = "4ZpD6AuHYGukGsKIC4yAqd3TtYmBNy7Zs0q7OP6hSvw11jWnPLzHn01k54xQGYEN"

# 测试不同的端点
TEST_URLS = [
    ('testnet.binancefuture.com', '/fapi/v2'),  # USDT期货测试网 v2
    ('testnet.binancefuture.com', '/fapi/v1'),  # USDT期货测试网 v1
    ('testnet.binance.vision', '/fapi/v2'),      # 另一个测试网 v2
    ('testnet.binance.vision', '/fapi/v1'),      # 另一个测试网 v1
]

PROXY = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

def sign_request(params):
    """生成签名"""
    query = urlencode(params)
    signature = hmac.new(
        API_SECRET.encode(),
        query.encode(),
        hashlib.sha256
    ).hexdigest()
    return signature

def test_endpoint(host, path):
    """测试端点"""
    print(f"\n{'='*60}")
    print(f"测试: https://{host}{path}")
    print(f"{'='*60}")
    
    headers = {'X-MBX-APIKEY': API_KEY}
    
    # 1. Ping测试(无需签名)
    try:
        url = f"https://{host}{path}/ping"
        print(f"\n1️⃣ Ping测试: {url}")
        r = requests.get(url, proxies=PROXY, timeout=5)
        print(f"   ✅ 状态码: {r.status_code}")
        if r.status_code == 200:
            print(f"   ✅ 响应: {r.json() if r.text else '{}'}")
        else:
            print(f"   ❌ 响应: {r.text}")
    except Exception as e:
        print(f"   ❌ 失败: {e}")
        return False
    
    # 2. 服务器时间(无需签名)
    try:
        url = f"https://{host}{path}/time"
        print(f"\n2️⃣ 服务器时间: {url}")
        r = requests.get(url, proxies=PROXY, timeout=5)
        print(f"   ✅ 状态码: {r.status_code}")
        if r.status_code == 200:
            data = r.json()
            print(f"   ✅ 服务器时间: {data.get('serverTime')}")
        else:
            print(f"   ❌ 响应: {r.text}")
    except Exception as e:
        print(f"   ❌ 失败: {e}")
    
    # 3. 账户信息(需要签名)
    try:
        url = f"https://{host}{path}/account"
        print(f"\n3️⃣ 账户信息(需签名): {url}")
        
        params = {'timestamp': int(time.time() * 1000)}
        params['signature'] = sign_request(params)
        
        r = requests.get(url, params=params, headers=headers, proxies=PROXY, timeout=5)
        print(f"   状态码: {r.status_code}")
        
        if r.status_code == 200:
            data = r.json()
            print(f"   ✅ 账户信息获取成功!")
            if 'totalWalletBalance' in data:
                print(f"   💰 总余额: {data['totalWalletBalance']} USDT")
            return True
        else:
            print(f"   ❌ 响应: {r.text}")
            data = r.json() if r.text else {}
            if data.get('code') == -2015:
                print(f"\n   ⚠️  错误-2015: API密钥权限不足")
                print(f"   可能原因:")
                print(f"   1. API密钥未启用期货权限")
                print(f"   2. API密钥来自错误的平台")
                print(f"   3. IP被限制")
    except Exception as e:
        print(f"   ❌ 失败: {e}")
    
    return False

def main():
    print("\n" + "="*60)
    print("🔍 币安期货API诊断工具")
    print("="*60)
    print(f"\nAPI密钥: {API_KEY[:10]}...{API_KEY[-4:]}")
    print(f"代理: 127.0.0.1:7890")
    
    success = False
    for host, path in TEST_URLS:
        if test_endpoint(host, path):
            success = True
            print(f"\n✅ 找到有效端点: https://{host}{path}")
            break
    
    if not success:
        print("\n" + "="*60)
        print("❌ 所有端点测试失败")
        print("="*60)
        print("\n💡 建议:")
        print("1. 确认API密钥来自: https://testnet.binancefuture.com/")
        print("2. 检查API权限设置:")
        print("   ☑️ Enable Reading")
        print("   ☑️ Enable Futures (重要!)")
        print("3. 如使用IP白名单,添加您的代理IP")
        print("4. 尝试删除并重新创建API密钥")

if __name__ == '__main__':
    main()
