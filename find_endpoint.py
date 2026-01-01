"""
全面测试 - 找出正确的API端点
"""
import requests
import hmac
import hashlib
import time
from urllib.parse import urlencode

API_KEY = "u3xaV0VyqsO2WyzPbuySf5rxlyj9hBNWUOUSCdjYA988pzDrCJPJkIytFJg1D7DA"
API_SECRET = "8e1zCNMmHJ8Sj3oGCE4H6smlSiIIJJbWjsSIDX8ux7KAw22MnIHbKZR89blsptXx"

PROXY = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

def sign(params):
    query = urlencode(params)
    return hmac.new(API_SECRET.encode(), query.encode(), hashlib.sha256).hexdigest()

TEST_CONFIGS = [
    ("testnet.binance.vision现货", "https://testnet.binance.vision", "/api/v3/account"),
    ("testnet.binancefuture.com期货", "https://testnet.binancefuture.com", "/fapi/v2/account"),
    ("binance.com正式网现货", "https://api.binance.com", "/api/v3/account"),
    ("binance.com正式网期货", "https://fapi.binance.com", "/fapi/v2/account"),
]

print("\n" + "="*70)
print("🔍 全面API端点测试")
print("="*70)

success_found = False

for name, base_url, endpoint in TEST_CONFIGS:
    print(f"\n{'='*70}")
    print(f"测试: {name}")
    print(f"URL: {base_url}{endpoint}")
    print(f"{'='*70}")
    
    try:
        params = {
            'timestamp': int(time.time() * 1000),
            'recvWindow': 60000
        }
        params['signature'] = sign(params)
        headers = {'X-MBX-APIKEY': API_KEY}
        
        response = requests.get(
            f"{base_url}{endpoint}",
            params=params,
            headers=headers,
            proxies=PROXY,
            timeout=10
        )
        
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            print(f"✅ ✅ ✅ 成功! ✅ ✅ ✅")
            data = response.json()
            
            # 现货账户
            if 'balances' in data:
                print(f"\n💰 现货账户余额:")
                for balance in data['balances'][:5]:  # 显示前5个
                    if float(balance['free']) > 0:
                        print(f"   {balance['asset']}: {balance['free']}")
            
            # 期货账户
            if 'totalWalletBalance' in data:
                print(f"\n💰 期货账户余额:")
                print(f"   总余额: {data['totalWalletBalance']} USDT")
                print(f"   可用余额: {data.get('availableBalance')} USDT")
            
            success_found = True
            print(f"\n✅ 找到有效的API端点: {base_url}")
            break
        else:
            print(f"❌ 失败")
            print(f"   响应: {response.text[:200]}")
            
    except Exception as e:
        print(f"❌ 异常: {str(e)[:100]}")

print("\n" + "="*70)
if success_found:
    print("✅ 测试成功! 系统将使用上述端点")
else:
    print("❌ 所有端点测试失败")
    print("\n可能原因:")
    print("1. API密钥未正确创建")
    print("2. 期货权限未正确启用")  
    print("3. IP被限制(如使用了IP白名单)")
    print("\n建议:")
    print("→ 检查API密钥创建时的权限设置")
    print("→ 确认是否设置了IP白名单限制")
    print("→ 尝试在网页上直接查看API密钥详情")
print("="*70)
