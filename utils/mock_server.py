
from flask import Flask, request, jsonify
from loguru import logger

# 配置loguru日志 - 只输出到控制台
logger.remove()  # 移除默认处理器
logger.add(
    sink=lambda msg: print(msg, end=''),  # 输出到控制台
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{line} | {message}",
    level="INFO"
)

app = Flask(__name__)

@app.route('/v1/activities', methods=['POST'])
def loloyal_mock():
    # 获取请求数据
    data = request.get_json()
    if not data:
        logger.error('请求数据为空')
        return jsonify({'error': '请求数据不能为空'}), 400
    
    # 必填参数列表
    required_fields = ['user_id', 'activity_type', 'points']
    
    # 检查必填参数
    missing_fields = []
    for field in required_fields:
        if field not in data or data[field] is None or data[field] == '':
            missing_fields.append(field)
    
    if missing_fields:
        logger.error(f'缺少必填参数: {missing_fields}')
        return jsonify({'error': f'缺少必填参数: {", ".join(missing_fields)}'}), 400
    
    # 记录接收到的参数
    logger.info(f'接收到参数: user_id={data["user_id"]}, activity_type={data["activity_type"]}, points={data["points"]}')
    
    # 返回成功响应
    return jsonify({
        'status': 'success',
        'message': '活动请求处理成功',
        'data': {
            'user_id': data['user_id'],
            'activity_type': data['activity_type'],
            'points': data['points']
        }
    })

def main():
    logger.info('Starting mock server...')
    app.run(host='127.0.0.1', port=5000, debug=True)
