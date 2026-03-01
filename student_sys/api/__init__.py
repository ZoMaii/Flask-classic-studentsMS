from .student import student_bp

def register_blueprints(app):
    """注册所有蓝图"""
    app.register_blueprint(student_bp)