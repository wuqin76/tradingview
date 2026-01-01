"""
TradingView Webhook服务器
接收信号并执行交易
"""
from flask import Flask, request, jsonify
import logging
import json
from binance_client import BinanceFuturesClient
from config import Config

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局客户端实例
client = None


def parse_tradingview_signal(data: dict) -> dict:
    """解析TradingView信号"""
    return {
        'secret': data.get('secret'),
        'action': data.get('action'),  # BUY, SELL, CLOSE
        'symbol': data.get('symbol'),
        'quantity': float(data.get('quantity', 0)),
        'price': float(data.get('price', 0)),
        'timestamp': data.get('timestamp')
    }


@app.route('/webhook', methods=['POST'])
def webhook():
    """接收TradingView webhook信号"""
    try:
        # 获取JSON数据
        data = request.get_json()
        logger.info(f"📨 收到webhook信号: {json.dumps(data, indent=2)}")
        
        # 验证密钥
        if data.get('secret') != Config.WEBHOOK_SECRET:
            logger.warning("❌ Webhook密钥验证失败")
            return jsonify({'status': 'error', 'message': '无效的密钥'}), 401
        
        # 解析信号
        signal = parse_tradingview_signal(data)
        action = signal['action'].upper()
        symbol = signal['symbol']
        quantity = signal['quantity']
        
        logger.info(f"📊 信号解析:")
        logger.info(f"   动作: {action}")
        logger.info(f"   交易对: {symbol}")
        logger.info(f"   数量: {quantity}")
        
        # 执行交易
        result = execute_trade(signal)
        
        return jsonify({
            'status': 'success',
            'signal': signal,
            'result': result
        })
        
    except Exception as e:
        logger.error(f"❌ Webhook处理失败: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


def execute_trade(signal: dict) -> dict:
    """执行交易"""
    global client
    
    action = signal['action'].upper()
    symbol = signal['symbol']
    quantity = signal['quantity']
    
    result = {'success': False, 'message': ''}
    
    try:
        # 设置杠杆和保证金模式
        client.set_leverage(symbol, Config.LEVERAGE)
        client.change_margin_type(symbol, Config.MARGIN_TYPE)
        
        if action == 'BUY':
            # 做多
            logger.info(f"🔵 执行做多: {symbol} 数量: {quantity}")
            order = client.place_market_order(
                symbol=symbol,
                side='BUY',
                quantity=quantity,
                position_side=Config.POSITION_SIDE if Config.POSITION_SIDE != 'BOTH' else None
            )
            result['success'] = True
            result['message'] = f"做多订单已创建: {order.get('orderId')}"
            result['order'] = order
            
        elif action == 'SELL':
            # 做空
            logger.info(f"🔴 执行做空: {symbol} 数量: {quantity}")
            order = client.place_market_order(
                symbol=symbol,
                side='SELL',
                quantity=quantity,
                position_side=Config.POSITION_SIDE if Config.POSITION_SIDE != 'BOTH' else None
            )
            result['success'] = True
            result['message'] = f"做空订单已创建: {order.get('orderId')}"
            result['order'] = order
            
        elif action == 'CLOSE':
            # 平仓
            logger.info(f"⚪ 执行平仓: {symbol}")
            positions = client.get_positions(symbol)
            
            for pos in positions:
                position_amt = float(pos['positionAmt'])
                if position_amt == 0:
                    continue
                
                side = 'SELL' if position_amt > 0 else 'BUY'
                quantity = abs(position_amt)
                
                order = client.place_market_order(
                    symbol=symbol,
                    side=side,
                    quantity=quantity,
                    position_side=pos.get('positionSide')
                )
            
            result['success'] = True
            result['message'] = f"持仓已平仓"
            
        else:
            result['message'] = f"未知动作: {action}"
        
    except Exception as e:
        logger.error(f"❌ 交易执行失败: {e}")
        result['message'] = str(e)
    
    return result


@app.route('/status', methods=['GET'])
def status():
    """获取系统状态"""
    try:
        account = client.get_account_info()
        positions = client.get_positions()
        
        return jsonify({
            'status': 'running',
            'config': {
                'environment': Config.ENVIRONMENT,
                'contract_type': Config.CONTRACT_TYPE,
                'leverage': Config.LEVERAGE,
                'position_side': Config.POSITION_SIDE,
                'margin_type': Config.MARGIN_TYPE
            },
            'account': {
                'total_balance': account['total_balance'],
                'available_balance': account['available_balance']
            },
            'positions': len(positions)
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/', methods=['GET'])
def index():
    """首页"""
    return """
    <h1>🚀 TradingView Binance Futures Bot</h1>
    <p>服务器运行中...</p>
    <ul>
        <li>Webhook端点: <code>POST /webhook</code></li>
        <li>状态查询: <code>GET /status</code></li>
    </ul>
    """


def main():
    """启动服务器"""
    global client
    
    print("\n" + "=" * 60)
    print("🚀 TradingView Binance Webhook 服务器")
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
        # 初始化客户端
        print("🔧 初始化币安客户端...")
        client = BinanceFuturesClient()
        
        # 测试连接
        print("\n📡 测试API连接...")
        if not client.test_connectivity():
            print("❌ API连接失败,请检查配置")
            return
        
        # 获取账户信息
        print("\n💰 获取账户信息...")
        account = client.get_account_info()
        
        print("\n" + "=" * 60)
        print(f"✅ 服务器启动成功!")
        print(f"📡 监听端口: {Config.WEBHOOK_PORT}")
        print(f"🔗 Webhook URL: http://YOUR_SERVER_IP:{Config.WEBHOOK_PORT}/webhook")
        print(f"📊 状态页面: http://YOUR_SERVER_IP:{Config.WEBHOOK_PORT}/status")
        print("=" * 60 + "\n")
        
        # 启动Flask服务器
        app.run(
            host='0.0.0.0',
            port=Config.WEBHOOK_PORT,
            debug=False
        )
        
    except Exception as e:
        print(f"\n❌ 服务器启动失败: {e}")
        logger.exception("详细错误信息:")


if __name__ == '__main__':
    main()
