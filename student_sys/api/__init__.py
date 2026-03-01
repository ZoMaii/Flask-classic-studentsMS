from flask import render_template
from .student import student_bp

def register_blueprints(app):
    """注册所有蓝图"""
    app.register_blueprint(student_bp)

    # 首页路由，默认使用独立 Node 节点，方便学习 VUE 前端边缘节点对接。
    @app.route('/')
    def index():
        return render_template('Node/index.html')

    # Jinja 模板路由，方便统一管理，不利于用户体验感的一体化开发。
    @app.route('/Jinja')
    def iJinja():
        return render_template('Jinja/index.html')