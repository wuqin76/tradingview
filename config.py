"""
配置管理
使用币安官方SDK
"""
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """统一配置类"""
    
    # API密钥
    API_KEY = os.getenv('BINANCE_API_KEY', '')
    API_SECRET = os.getenv('BINANCE_API_SECRET', '')
    
    # 环境配置
    ENVIRONMENT = os.getenv('ENVIRONMENT', 'testnet')  # production 或 testnet
    
    # 代理配置
    PROXY_ENABLED = os.getenv('PROXY_ENABLED', 'false').lower() == 'true'
    PROXY_HOST = os.getenv('PROXY_HOST', '127.0.0.1')
    PROXY_PORT = int(os.getenv('PROXY_PORT', '7890'))
    
    # 合约类型
    CONTRACT_TYPE = os.getenv('CONTRACT_TYPE', 'usds-futures')  # usds-futures 或 coin-futures
    
    # 交易参数
    LEVERAGE = int(os.getenv('LEVERAGE', '5'))
    POSITION_SIDE = os.getenv('POSITION_SIDE', 'BOTH')  # BOTH, LONG, SHORT
    MARGIN_TYPE = os.getenv('MARGIN_TYPE', 'CROSSED')  # CROSSED 或 ISOLATED
    
    # Webhook配置
    WEBHOOK_SECRET = os.getenv('WEBHOOK_SECRET', 'your_webhook_secret_here')
    WEBHOOK_PORT = int(os.getenv('WEBHOOK_PORT', '5000'))
    
    @classmethod
    def get_base_url(cls):
        """根据环境和合约类型返回API端点"""
        if cls.CONTRACT_TYPE == 'usds-futures':
            # USDT本位合约
            if cls.ENVIRONMENT == 'production':
                return 'https://fapi.binance.com'
            else:  # testnet
                # 期货测试网的正确端点
                return 'https://testnet.binancefuture.com'
        else:  # coin-futures
            # 币本位合约
            if cls.ENVIRONMENT == 'production':
                return 'https://dapi.binance.com'
            else:  # testnet
                return 'https://testnet.binancefuture.com'
    
    @classmethod
    def get_proxies(cls):
        """返回代理配置"""
        if cls.PROXY_ENABLED:
            proxy_url = f'http://{cls.PROXY_HOST}:{cls.PROXY_PORT}'
            return {
                'http': proxy_url,
                'https': proxy_url
            }
        return None
    
    @classmethod
    def validate(cls):
        """验证配置"""
        errors = []
        
        if not cls.API_KEY:
            errors.append('❌ BINANCE_API_KEY 未设置')
        if not cls.API_SECRET:
            errors.append('❌ BINANCE_API_SECRET 未设置')
        
        if cls.ENVIRONMENT not in ['production', 'testnet']:
            errors.append(f'❌ 无效的ENVIRONMENT: {cls.ENVIRONMENT}')
        
        if cls.CONTRACT_TYPE not in ['usds-futures', 'coin-futures']:
            errors.append(f'❌ 无效的CONTRACT_TYPE: {cls.CONTRACT_TYPE}')
        
        if cls.LEVERAGE < 1 or cls.LEVERAGE > 125:
            errors.append(f'❌ 无效的LEVERAGE: {cls.LEVERAGE} (应在1-125之间)')
        
        if cls.POSITION_SIDE not in ['BOTH', 'LONG', 'SHORT']:
            errors.append(f'❌ 无效的POSITION_SIDE: {cls.POSITION_SIDE}')
        
        if cls.MARGIN_TYPE not in ['CROSSED', 'ISOLATED']:
            errors.append(f'❌ 无效的MARGIN_TYPE: {cls.MARGIN_TYPE}')
        
        return errors
    
    @classmethod
    def print_config(cls):
        """打印当前配置"""
        print("=" * 60)
        print("📋 当前配置")
        print("=" * 60)
        print(f"🌐 环境: {cls.ENVIRONMENT}")
        print(f"📊 合约类型: {cls.CONTRACT_TYPE}")
        print(f"🔗 API端点: {cls.get_base_url()}")
        print(f"🔑 API密钥: {cls.API_KEY[:10]}..." if cls.API_KEY else "🔑 API密钥: 未设置")
        print(f"🌍 代理: {'启用' if cls.PROXY_ENABLED else '禁用'}")
        if cls.PROXY_ENABLED:
            print(f"   └─ {cls.PROXY_HOST}:{cls.PROXY_PORT}")
        print(f"⚡ 杠杆: {cls.LEVERAGE}x")
        print(f"📌 仓位模式: {cls.POSITION_SIDE}")
        print(f"💰 保证金类型: {cls.MARGIN_TYPE}")
        print(f"🔒 Webhook端口: {cls.WEBHOOK_PORT}")
        print("=" * 60)
