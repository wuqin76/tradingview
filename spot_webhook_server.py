"""
现货Webhook服务器 - 接收TradingView信号
"""
from flask import Flask, request, jsonify
import logging
import json
from spot_client import SpotClient
from config import Config

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = None


@app.route('/webhook', methods=['POST'])
def webhook():
    """接收TradingView webhook"""
    try:
        data = request.get_json()
        logger.info(f"📨 收到信号: {json.dumps(data, indent=2)}")
        
        # 解析信号
        symbol = data.get('symbol', 'BTCUSDT')
        side = data.get('side', 'NONE').upper()
        quantity = float(data.get('quantity', 0))
        
        if side == 'NONE' or quantity <= 0:
            return jsonify({'status': 'ignored', 'message': '无效信号'})
        
        # 执行交易
        logger.info(f"📊 执行交易:")
        logger.info(f"   交易对: {symbol}")
        logger.info(f"   方向: {side}")
        logger.info(f"   数量: {quantity}")
        
        result = client.place_order(
            symbol=symbol,
            side=side,
            quantity=quantity
        )
        
        return jsonify({
            'status': 'success',
            'order_id': result['orderId'],
            'signal': data
        })
        
    except Exception as e:
        logger.error(f"❌ 处理失败: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/status', methods=['GET'])
def status():
    """查询状态"""
    try:
        account = client.get_account()
        usdt = client.get_balance('USDT')
        
        return jsonify({
            'status': 'running',
            'config': {
                'environment': Config.ENVIRONMENT,
                'api_endpoint': 'testnet.binance.vision'
            },
            'balance': {
                'USDT_free': usdt['free'],
                'USDT_locked': usdt['locked']
            }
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
    <h1>🚀 TradingView 现货交易机器人</h1>
    <p>服务器运行中...</p>
    <ul>
        <li>Webhook: <code>POST /webhook</code></li>
        <li>状态: <code>GET /status</code></li>
    </ul>
    <h2>TradingView Alert JSON格式:</h2>
    <pre>
{
    "symbol": "BTCUSDT",
    "side": "BUY",
    "quantity": 0.001
}
    </pre>
    """


def main():
    global client
    
    print("\n" + "="*60)
    print("🚀 TradingView 现货Webhook服务器")
    print("="*60 + "\n")
    
    Config.print_config()
    
    try:
        print("\n🔧 初始化客户端...")
        client = SpotClient()
        
        print("\n💰 获取账户信息...")
        client.get_account()
        
        print("\n" + "="*60)
        print(f"✅ 服务器启动成功!")
        print(f"📡 监听端口: {Config.WEBHOOK_PORT}")
        print(f"🔗 Webhook URL: http://YOUR_IP:{Config.WEBHOOK_PORT}/webhook")
        print(f"📊 状态页面: http://YOUR_IP:{Config.WEBHOOK_PORT}/status")
        print("="*60 + "\n")
        
        # Render.com 使用 PORT 环境变量
        import os
        port = int(os.environ.get('PORT', Config.WEBHOOK_PORT))
        app.run(host='0.0.0.0', port=port, debug=False)
        
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")


if __name__ == '__main__':
    main()
