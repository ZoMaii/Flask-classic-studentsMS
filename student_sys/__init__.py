from flask import Flask
from .extensions import db
from .api import register_blueprints
from .config import Config


def create_app(config=Config):
    """创建Flask应用实例"""
    app = Flask(__name__)
    # 加载配置
    app.config.from_object(config)

    # 初始化扩展
    db.init_app(app)

    # 注册蓝图
    register_blueprints(app)

    # 创建数据库表（首次运行时）
    with app.app_context():
        db.create_all()

    return app