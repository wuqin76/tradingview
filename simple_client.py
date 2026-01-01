"""
基于官方仓库的期货API客户端
使用requests库直接调用
"""
import hmac
import hashlib
import time
import requests
from urllib.parse import urlencode
from config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SimpleFuturesClient:
    """简化版期货客户端 - 直接调用API"""
    
    def __init__(self):
        """初始化"""
        self.api_key = Config.API_KEY
        self.api_secret = Config.API_SECRET
        self.base_url = Config.get_base_url()
        self.proxies = Config.get_proxies()
        
        logger.info(f"✅ 客户端初始化")
        logger.info(f"   API端点: {self.base_url}")
        logger.info(f"   代理: {'已启用' if self.proxies else '未启用'}")
    
    def _sign(self, params: dict) -> str:
        """生成签名"""
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _request(self, method: str, endpoint: str, params: dict = None, signed: bool = False):
        """发送请求"""
        url = f"{self.base_url}{endpoint}"
        headers = {'X-MBX-APIKEY': self.api_key}
        
        if params is None:
            params = {}
        
        # 签名请求
        if signed:
            params['timestamp'] = int(time.time() * 1000)
            params['signature'] = self._sign(params)
        
        try:
            if method == 'GET':
                response = requests.get(url, params=params, headers=headers, proxies=self.proxies, timeout=10)
            else:  # POST
                response = requests.post(url, data=params, headers=headers, proxies=self.proxies, timeout=10)
            
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            logger.error(f"请求失败: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"响应内容: {e.response.text}")
            raise
    
    def ping(self):
        """测试连接"""
        try:
            result = self._request('GET', '/fapi/v1/ping')
            logger.info("✅ Ping测试成功")
            return True
        except Exception as e:
            logger.error(f"❌ Ping测试失败: {e}")
            return False
    
    def get_server_time(self):
        """获取服务器时间"""
        try:
            result = self._request('GET', '/fapi/v1/time')
            logger.info(f"✅ 服务器时间: {result['serverTime']}")
            return result
        except Exception as e:
            logger.error(f"❌ 获取服务器时间失败: {e}")
            return None
    
    def get_account(self):
        """获取账户信息"""
        try:
            result = self._request('GET', '/fapi/v2/account', signed=True)
            
            # 提取USDT余额
            total_wallet = float(result.get('totalWalletBalance', 0))
            available = float(result.get('availableBalance', 0))
            
            logger.info(f"✅ 账户信息获取成功")
            logger.info(f"   总钱包余额: {total_wallet} USDT")
            logger.info(f"   可用余额: {available} USDT")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ 获取账户信息失败: {e}")
            raise
    
    def get_balance(self):
        """获取余额"""
        try:
            result = self._request('GET', '/fapi/v2/balance', signed=True)
            
            # 查找USDT余额
            usdt_balance = None
            for asset in result:
                if asset['asset'] == 'USDT':
                    usdt_balance = asset
                    break
            
            if usdt_balance:
                logger.info(f"✅ USDT余额:")
                logger.info(f"   钱包余额: {usdt_balance['balance']}")
                logger.info(f"   可用余额: {usdt_balance['availableBalance']}")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ 获取余额失败: {e}")
            raise
    
    def get_positions(self, symbol: str = None):
        """获取持仓"""
        try:
            params = {}
            if symbol:
                params['symbol'] = symbol
            
            result = self._request('GET', '/fapi/v2/positionRisk', params=params, signed=True)
            
            # 过滤非零持仓
            active_positions = [p for p in result if float(p['positionAmt']) != 0]
            
            logger.info(f"✅ 当前持仓: {len(active_positions)} 个")
            for pos in active_positions:
                logger.info(f"   {pos['symbol']}: {pos['positionAmt']} (未实现盈亏: {pos['unRealizedProfit']})")
            
            return active_positions
            
        except Exception as e:
            logger.error(f"❌ 获取持仓失败: {e}")
            raise
    
    def change_leverage(self, symbol: str, leverage: int):
        """设置杠杆"""
        try:
            params = {'symbol': symbol, 'leverage': leverage}
            result = self._request('POST', '/fapi/v1/leverage', params=params, signed=True)
            logger.info(f"✅ 杠杆设置成功: {symbol} -> {leverage}x")
            return result
        except Exception as e:
            logger.error(f"❌ 设置杠杆失败: {e}")
            return None
    
    def change_margin_type(self, symbol: str, margin_type: str):
        """更改保证金模式"""
        try:
            params = {'symbol': symbol, 'marginType': margin_type}
            result = self._request('POST', '/fapi/v1/marginType', params=params, signed=True)
            logger.info(f"✅ 保证金模式设置成功: {symbol} -> {margin_type}")
            return result
        except Exception as e:
            # 如果已经是该模式会报错,但这是正常的
            if "No need to change margin type" in str(e):
                logger.info(f"ℹ️  保证金模式已经是: {margin_type}")
                return True
            logger.error(f"❌ 更改保证金模式失败: {e}")
            return None
    
    def new_order(self, symbol: str, side: str, order_type: str, quantity: float, **kwargs):
        """下单"""
        try:
            params = {
                'symbol': symbol,
                'side': side.upper(),
                'type': order_type.upper(),
                'quantity': quantity
            }
            params.update(kwargs)
            
            result = self._request('POST', '/fapi/v1/order', params=params, signed=True)
            
            logger.info(f"✅ 订单创建成功:")
            logger.info(f"   订单ID: {result['orderId']}")
            logger.info(f"   交易对: {result['symbol']}")
            logger.info(f"   方向: {result['side']}")
            logger.info(f"   类型: {result['type']}")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ 下单失败: {e}")
            raise


def main():
    """测试函数"""
    print("\n" + "=" * 60)
    print("🚀 币安期货API测试 (官方方式)")
    print("=" * 60 + "\n")
    
    Config.print_config()
    
    errors = Config.validate()
    if errors:
        print("\n❌ 配置验证失败:")
        for error in errors:
            print(f"  {error}")
        return
    
    print("\n✅ 配置验证通过\n")
    
    try:
        client = SimpleFuturesClient()
        
        # 1. Ping测试
        print("\n📡 测试连接...")
        if not client.ping():
            print("❌ 连接失败")
            return
        
        # 2. 获取服务器时间
        print("\n🕐 获取服务器时间...")
        client.get_server_time()
        
        # 3. 获取账户信息
        print("\n💰 获取账户信息...")
        client.get_account()
        
        # 4. 获取余额
        print("\n💵 获取余额详情...")
        client.get_balance()
        
        # 5. 获取持仓
        print("\n📊 获取持仓...")
        client.get_positions()
        
        print("\n" + "=" * 60)
        print("✅ 所有测试通过!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        logger.exception("详细错误:")


if __name__ == '__main__':
    main()
