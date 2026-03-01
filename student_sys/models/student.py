from student_sys.extensions import db
from datetime import datetime


class Student(db.Model):
    """学生模型"""
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False, comment='学生姓名')
    age = db.Column(db.Integer, nullable=False, comment='学生年龄')
    gender = db.Column(db.String(10), nullable=False, comment='性别')
    major = db.Column(db.String(100), nullable=False, comment='专业')
    create_time = db.Column(db.DateTime, default=datetime.now, comment='创建时间')

    # 转换为字典（方便接口返回JSON）
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'gender': self.gender,
            'major': self.major,
            'create_time': self.create_time.strftime('%Y-%m-%d %H:%M:%S')
        }