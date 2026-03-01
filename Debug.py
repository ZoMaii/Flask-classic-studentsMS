#!/usr/bin/env python3
"""
开发环境快速预览脚本
仅用于本地开发调试，请勿在生产环境使用！
"""
import os
# 优先加载开发环境的环境变量
os.environ['FLASK_DEBUG'] = 'True'
os.environ['SECRET_KEY'] = 'dev-secret-key-123456'
os.environ['DATABASE_URL'] = 'sqlite:///dev_student.db'

from student_sys import create_app

# 创建开发环境的应用实例
app = create_app()

# 开发模式启动（自动重载、调试模式开启）
if __name__ == '__main__':
    print("="*50)
    print("🚀 学生管理系统 - 开发预览模式启动")
    print("🔗 访问地址: http://127.0.0.1:5000")
    print("📚 测试接口: http://127.0.0.1:5000/api/students")
    print("⚠️  仅用于开发调试，生产环境请使用 Gunicorn + Nginx")
    print("="*50)
    # 启动应用（开启调试、自动重载、允许外部访问）
    app.run(
        host='0.0.0.0',  # 允许局域网其他设备访问
        port=5000,       # 端口
        debug=True,      # 调试模式（报错时显示详细信息）
        use_reloader=True # 代码修改后自动重启
    )