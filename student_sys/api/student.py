from flask import Blueprint, request, jsonify
from student_sys.models.student import Student
from student_sys.extensions import db

# 创建蓝图（指定url_prefix，后续url_for用"student.函数名"）
student_bp = Blueprint('student', __name__, url_prefix='/api/students')


# 1. 获取所有学生（endpoint：student.get_all_students）
@student_bp.route('', methods=['GET'], endpoint='get_all_students')
def get_all_students():
    students = Student.query.all()
    return jsonify({
        'code': 200,
        'msg': 'success',
        'data': [s.to_dict() for s in students]
    })


# 2. 获取单个学生（endpoint：student.get_student）
@student_bp.route('/<int:student_id>', methods=['GET'], endpoint='get_student')
def get_student(student_id):
    student = Student.query.get_or_404(student_id)
    return jsonify({
        'code': 200,
        'msg': 'success',
        'data': student.to_dict()
    })


# 3. 添加学生（复用get_all_students的endpoint，因为URL相同）
@student_bp.route('', methods=['POST'], endpoint='add_student')
def add_student():
    data = request.get_json()
    # 简单参数校验
    required_fields = ['name', 'age', 'gender', 'major']
    if not all(field in data for field in required_fields):
        return jsonify({'code': 400, 'msg': '缺少必要参数'}), 400

    student = Student(
        name=data['name'],
        age=data['age'],
        gender=data['gender'],
        major=data['major']
    )
    db.session.add(student)
    db.session.commit()

    return jsonify({
        'code': 201,
        'msg': '添加成功',
        'data': student.to_dict()
    }), 201


# 4. 修改学生（endpoint：student.update_student）
@student_bp.route('/<int:student_id>', methods=['PUT'], endpoint='update_student')
def update_student(student_id):
    student = Student.query.get_or_404(student_id)
    data = request.get_json()

    # 更新字段（只更新传入的字段）
    if 'name' in data:
        student.name = data['name']
    if 'age' in data:
        student.age = data['age']
    if 'gender' in data:
        student.gender = data['gender']
    if 'major' in data:
        student.major = data['major']

    db.session.commit()
    return jsonify({
        'code': 200,
        'msg': '修改成功',
        'data': student.to_dict()
    })


# 5. 删除学生（endpoint：student.delete_student）
@student_bp.route('/<int:student_id>', methods=['DELETE'], endpoint='delete_student')
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({
        'code': 200,
        'msg': '删除成功'
    })