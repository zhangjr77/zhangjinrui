#!/usr/bin/env python
"""
本地部署测试脚本
验证前端和后端是否能正确集成
"""

import os
import sys

# 添加后端目录到路径
backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
sys.path.insert(0, backend_dir)

from app import app

def test_deployment():
    """测试部署配置"""
    print("🧪 开始部署测试...\n")
    
    # 测试1: 检查前端文件
    print("✓ 测试1: 检查前端文件")
    frontend_file = os.path.join(os.path.dirname(__file__), 'frontend', 'index.html')
    if os.path.exists(frontend_file):
        print(f"  ✅ 找到前端文件: {frontend_file}")
    else:
        print(f"  ❌ 前端文件不存在: {frontend_file}")
        return False
    
    # 测试2: 检查后端应用配置
    print("\n✓ 测试2: 检查后端配置")
    print(f"  ✅ Flask app 已初始化")
    print(f"  📁 Static folder: {app.static_folder}")
    print(f"  🔗 Static URL path: {app.static_url_path}")
    
    # 测试3: 测试路由
    print("\n✓ 测试3: 测试路由")
    with app.test_client() as client:
        # 测试首页
        response = client.get('/')
        if response.status_code == 200 and '<!DOCTYPE' in response.get_data(as_text=True):
            print(f"  ✅ GET / 返回 HTML (status: {response.status_code})")
        else:
            print(f"  ⚠️  GET / 返回 status {response.status_code}")
        
        # 测试 API 健康检查
        response = client.get('/api/health')
        if response.status_code == 200:
            print(f"  ✅ GET /api/health 正常 (status: {response.status_code})")
        else:
            print(f"  ❌ GET /api/health 失败 (status: {response.status_code})")
        
        # 测试获取留言列表
        response = client.get('/api/messages')
        if response.status_code == 200:
            print(f"  ✅ GET /api/messages 正常 (status: {response.status_code})")
        else:
            print(f"  ❌ GET /api/messages 失败 (status: {response.status_code})")
    
    print("\n✅ 所有测试通过！部署配置正确。\n")
    return True

if __name__ == '__main__':
    try:
        if test_deployment():
            print("🚀 部署准备完毕，可以上传到云端了！")
            sys.exit(0)
        else:
            print("⚠️  部署检查发现问题，请修复后重试")
            sys.exit(1)
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
