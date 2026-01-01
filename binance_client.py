"""
币安期货API客户端
使用官方 binance-connector-python SDK
"""
import logging
from typing import Optional, Dict, Any
from config import Config

# 根据配置导入对应的SDK
if Config.CONTRACT_TYPE == 'usds-futures':
    from binance_sdk_derivatives_trading_usds_futures.derivatives_trading_usds_futures import (
        DerivativesTradingUsdsFutures as FuturesClient
    )
    from binance_common.configuration import ConfigurationRestAPI
else:  # coin-futures
    from binance_sdk_derivatives_trading_coin_futures.derivatives_trading_coin_futures import (
        DerivativesTradingCoinFutures as FuturesClient
    )
    from binance_common.configuration import ConfigurationRestAPI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BinanceFuturesClient:
    """币安期货交易客户端"""
    
    def __init__(self):
        """初始化客户端"""
        # 获取API端点
        base_url = Config.get_base_url()
        
        # 创建配置
        config = ConfigurationRestAPI(
            api_key=Config.API_KEY,
            api_secret=Config.API_SECRET,
            base_path=base_url
        )
        
        # 创建客户端
        self.client = FuturesClient(config_rest_api=config)
        
        # 代理配置 (如果需要)
        self.proxies = Config.get_proxies()
        
        logger.info(f"✅ 币安期货客户端初始化成功")
        logger.info(f"   合约类型: {Config.CONTRACT_TYPE}")
        logger.info(f"   API端点: {base_url}")
        logger.info(f"   代理: {'已启用' if self.proxies else '未启用'}")
    
    def test_connectivity(self) -> bool:
        """测试连接"""
        try:
            # 获取服务器时间作为连接测试
            response = self.client.rest_api.check_server_time()
            logger.info("✅ API连接测试成功")
            return True
        except Exception as e:
            logger.error(f"❌ API连接测试失败: {e}")
            return False
    
    def get_account_info(self) -> Dict[str, Any]:
        """获取账户信息"""
        try:
            response = self.client.rest_api.account_information_v2()
            data = response.data()
            
            # 解析账户信息
            account_info = {
                'total_balance': 0,
                'available_balance': 0,
                'assets': []
            }
            
            if isinstance(data, dict):
                # 计算总余额
                assets = data.get('assets', [])
                for asset in assets:
                    if asset.get('asset') == 'USDT':
                        account_info['total_balance'] = float(asset.get('walletBalance', 0))
                        account_info['available_balance'] = float(asset.get('availableBalance', 0))
                        break
                
                account_info['assets'] = assets
            
            logger.info(f"✅ 账户信息获取成功")
            logger.info(f"   总余额: {account_info['total_balance']} USDT")
            logger.info(f"   可用余额: {account_info['available_balance']} USDT")
            
            return account_info
            
        except Exception as e:
            logger.error(f"❌ 获取账户信息失败: {e}")
            raise
    
    def get_positions(self, symbol: Optional[str] = None) -> list:
        """获取持仓信息"""
        try:
            params = {}
            if symbol:
                params['symbol'] = symbol
            
            response = self.client.rest_api.position_information(**params)
            positions = response.data()
            
            # 过滤掉空仓位
            active_positions = []
            if isinstance(positions, list):
                active_positions = [
                    pos for pos in positions 
                    if float(pos.get('positionAmt', 0)) != 0
                ]
            
            logger.info(f"✅ 持仓信息获取成功: 当前持仓 {len(active_positions)} 个")
            return active_positions
            
        except Exception as e:
            logger.error(f"❌ 获取持仓信息失败: {e}")
            raise
    
    def set_leverage(self, symbol: str, leverage: int) -> bool:
        """设置杠杆"""
        try:
            response = self.client.rest_api.change_initial_leverage(
                symbol=symbol,
                leverage=leverage
            )
            logger.info(f"✅ 杠杆设置成功: {symbol} -> {leverage}x")
            return True
            
        except Exception as e:
            logger.error(f"❌ 设置杠杆失败: {e}")
            return False
    
    def change_margin_type(self, symbol: str, margin_type: str) -> bool:
        """更改保证金模式"""
        try:
            response = self.client.rest_api.change_margin_type(
                symbol=symbol,
                margin_type=margin_type
            )
            logger.info(f"✅ 保证金模式设置成功: {symbol} -> {margin_type}")
            return True
            
        except Exception as e:
            # 如果已经是该模式,会报错但实际上是成功的
            if "No need to change margin type" in str(e):
                logger.info(f"ℹ️  保证金模式已经是: {margin_type}")
                return True
            logger.error(f"❌ 更改保证金模式失败: {e}")
            return False
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        position_side: Optional[str] = None
    ) -> Dict[str, Any]:
        """下市价单"""
        try:
            params = {
                'symbol': symbol,
                'side': side.upper(),  # BUY 或 SELL
                'type': 'MARKET',
                'quantity': quantity
            }
            
            # 如果使用双向持仓模式
            if position_side:
                params['position_side'] = position_side
            
            response = self.client.rest_api.new_order(**params)
            order = response.data()
            
            logger.info(f"✅ 订单创建成功:")
            logger.info(f"   交易对: {symbol}")
            logger.info(f"   方向: {side}")
            logger.info(f"   数量: {quantity}")
            logger.info(f"   订单ID: {order.get('orderId')}")
            
            return order
            
        except Exception as e:
            logger.error(f"❌ 下单失败: {e}")
            raise
    
    def close_all_positions(self) -> bool:
        """平掉所有持仓"""
        try:
            positions = self.get_positions()
            
            if not positions:
                logger.info("ℹ️  当前无持仓")
                return True
            
            for pos in positions:
                symbol = pos['symbol']
                position_amt = float(pos['positionAmt'])
                
                if position_amt == 0:
                    continue
                
                # 确定平仓方向
                side = 'SELL' if position_amt > 0 else 'BUY'
                quantity = abs(position_amt)
                
                logger.info(f"平仓: {symbol} {side} {quantity}")
                
                self.place_market_order(
                    symbol=symbol,
                    side=side,
                    quantity=quantity,
                    position_side=pos.get('positionSide')
                )
            
            logger.info("✅ 所有持仓已平仓")
            return True
            
        except Exception as e:
            logger.error(f"❌ 平仓失败: {e}")
            return False


def main():
    """测试函数"""
    print("\n" + "=" * 60)
    print("🚀 币安期货API测试")
    print("=" * 60 + "\n")
    
    # 打印配置
    Config.print_config()
    
    # 验证配置
    errors = Config.validate()
    if errors:
        print("\n❌ 配置验证失败:")
        for error in errors:
            print(f"  {error}")
        return
    
    print("\n✅ 配置验证通过\n")
    
    try:
        # 创建客户端
        client = BinanceFuturesClient()
        
        # 测试连接
        print("\n📡 测试API连接...")
        if not client.test_connectivity():
            print("❌ 连接测试失败,请检查网络和代理设置")
            return
        
        # 获取账户信息
        print("\n💰 获取账户信息...")
        account = client.get_account_info()
        
        # 获取持仓
        print("\n📊 获取当前持仓...")
        positions = client.get_positions()
        
        if positions:
            print(f"\n当前持仓:")
            for pos in positions:
                print(f"  {pos['symbol']}: {pos['positionAmt']} (未实现盈亏: {pos.get('unRealizedProfit', 0)})")
        else:
            print("\n当前无持仓")
        
        print("\n✅ 所有测试通过!")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        logger.exception("详细错误信息:")


if __name__ == '__main__':
    main()
