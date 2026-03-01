from student_sys import create_app

# 创建应用实例
app = create_app()

if __name__ == '__main__':
    # 开发环境启动（生产环境用Gunicorn）
    app.run(host='0.0.0.0', port=5000)