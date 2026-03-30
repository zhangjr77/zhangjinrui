import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import sqlite3
import json

# 获取项目根目录
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(PROJECT_ROOT, 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
CORS(app)

# 使用环保的数据库路径
DATABASE = 'messages.db'

def get_db_path():
    """获取数据库路径"""
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(backend_dir, DATABASE)

# 初始化数据库
def init_db():
    db_path = get_db_path()
    if not os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

# 获取所有留言
@app.route('/api/messages', methods=['GET'])
def get_messages():
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM messages ORDER BY created_at DESC')
        messages = cursor.fetchall()
        conn.close()
        
        result = []
        for msg in messages:
            result.append({
                'id': msg['id'],
                'name': msg['name'],
                'email': msg['email'],
                'content': msg['content'],
                'created_at': msg['created_at']
            })
        
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# 添加留言
@app.route('/api/messages', methods=['POST'])
def add_message():
    try:
        data = request.json
        
        # 验证输入
        if not data.get('name') or not data.get('email') or not data.get('content'):
            return jsonify({
                'success': False,
                'error': '名字、邮箱和内容都是必填的'
            }), 400
        
        db_path = get_db_path()
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO messages (name, email, content) VALUES (?, ?, ?)',
            (data['name'], data['email'], data['content'])
        )
        conn.commit()
        
        msg_id = cursor.lastrowid
        conn.close()
        
        return jsonify({
            'success': True,
            'message': '留言添加成功',
            'id': msg_id
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# 删除留言
@app.route('/api/messages/<int:msg_id>', methods=['DELETE'])
def delete_message(msg_id):
    try:
        db_path = get_db_path()
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM messages WHERE id = ?', (msg_id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({
                'success': False,
                'error': '留言不存在'
            }), 404
        
        conn.close()
        return jsonify({
            'success': True,
            'message': '留言删除成功'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# 健康检查
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

# 前端路由 - 提供静态文件
@app.route('/', methods=['GET'])
def serve_index():
    """提供前端首页"""
    try:
        return send_from_directory(app.static_folder, 'index.html')
    except:
        # 如果文件不存在，返回简单的 HTML
        return '''
        <!DOCTYPE html>
        <html>
        <head><title>留言板</title></head>
        <body>
            <h1>留言板系统</h1>
            <p>API 服务器正在运行</p>
            <a href="/api/messages">查看留言 API</a>
        </body>
        </html>
        '''

@app.route('/<path:path>', methods=['GET'])
def serve_files(path):
    """提供其他静态文件"""
    try:
        return send_from_directory(app.static_folder, path)
    except:
        return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
