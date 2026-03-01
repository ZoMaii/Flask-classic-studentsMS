import os
from dotenv import load_dotenv

# 加载.env环境变量
load_dotenv()

class Config:
    """基础配置（生产/开发共用）"""
    # 数据库连接（SQLite）
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///student.db')
    # 关闭不必要的警告
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # 密钥（生产环境请修改为随机字符串）
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-123456')
    # 调试模式（生产环境需设为False）
    DEBUG = os.getenv('FLASK_DEBUG', 'False') == 'True'