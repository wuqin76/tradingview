"""
现货交易客户端 - testnet.binance.vision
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


class SpotClient:
    """现货交易客户端"""
    
    def __init__(self):
        self.api_key = Config.API_KEY
        self.api_secret = Config.API_SECRET
        self.base_url = "https://testnet.binance.vision"
        self.proxies = Config.get_proxies()
        
        logger.info(f"✅ 现货客户端初始化")
        logger.info(f"   API端点: {self.base_url}")
        logger.info(f"   代理: {'已启用' if self.proxies else '未启用'}")
    
    def _sign(self, params: dict) -> str:
        """生成签名"""
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    def _request(self, method: str, endpoint: str, params: dict = None, signed: bool = False):
        """发送请求"""
        url = f"{self.base_url}{endpoint}"
        headers = {'X-MBX-APIKEY': self.api_key}
        
        if params is None:
            params = {}
        
        if signed:
            params['timestamp'] = int(time.time() * 1000)
            params['recvWindow'] = 60000  # 60秒时间窗口
            params['signature'] = self._sign(params)
        
        try:
            if method == 'GET':
                response = requests.get(url, params=params, headers=headers, 
                                       proxies=self.proxies, timeout=10)
            else:
                response = requests.post(url, data=params, headers=headers, 
                                        proxies=self.proxies, timeout=10)
            
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            logger.error(f"请求失败: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"响应: {e.response.text}")
            raise
    
    def get_account(self):
        """获取账户信息"""
        try:
            result = self._request('GET', '/api/v3/account', signed=True)
            
            logger.info("✅ 账户信息获取成功")
            for balance in result.get('balances', [])[:10]:
                free = float(balance['free'])
                if free > 0:
                    logger.info(f"   {balance['asset']}: {free}")
            
            return result
        except Exception as e:
            logger.error(f"❌ 获取账户失败: {e}")
            raise
    
    def get_balance(self, asset: str = 'USDT'):
        """获取指定资产余额"""
        try:
            account = self.get_account()
            for balance in account.get('balances', []):
                if balance['asset'] == asset:
                    return {
                        'asset': asset,
                        'free': float(balance['free']),
                        'locked': float(balance['locked'])
                    }
            return {'asset': asset, 'free': 0.0, 'locked': 0.0}
        except Exception as e:
            logger.error(f"❌ 获取余额失败: {e}")
            raise
    
    def place_order(self, symbol: str, side: str, quantity: float, order_type: str = 'MARKET'):
        """下单"""
        try:
            params = {
                'symbol': symbol,
                'side': side.upper(),
                'type': order_type.upper(),
                'quantity': quantity
            }
            
            result = self._request('POST', '/api/v3/order', params=params, signed=True)
            
            logger.info(f"✅ 订单创建成功:")
            logger.info(f"   订单ID: {result['orderId']}")
            logger.info(f"   交易对: {result['symbol']}")
            logger.info(f"   方向: {result['side']}")
            logger.info(f"   数量: {result.get('executedQty', quantity)}")
            
            return result
        except Exception as e:
            logger.error(f"❌ 下单失败: {e}")
            raise


def main():
    """测试"""
    print("\n" + "="*60)
    print("🧪 现货测试网测试")
    print("="*60 + "\n")
    
    Config.print_config()
    
    try:
        client = SpotClient()
        
        print("\n💰 获取账户信息...")
        client.get_account()
        
        print("\n💵 获取USDT余额...")
        usdt = client.get_balance('USDT')
        print(f"   可用: {usdt['free']} USDT")
        print(f"   冻结: {usdt['locked']} USDT")
        
        print("\n✅ 测试完成!")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")


if __name__ == '__main__':
    main()
