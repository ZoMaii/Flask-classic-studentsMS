# 学生管理系统（Flask + Gunicorn + Nginx）
一个简单的学生信息增删改查系统，基于Flask构建，适配生产环境部署。

## 环境要求
- Python 3.8+
- Nginx
- pip

## 部署步骤
1. 克隆/下载项目到服务器
2. 创建虚拟环境：`python -m venv venv`
3. 激活虚拟环境：`source venv/bin/activate`（Linux/Mac）或 `venv\Scripts\activate`（Windows）
4. 安装依赖：`pip install -r requirements.txt`
5. 修改Nginx配置文件中的项目路径，并重载Nginx：`nginx -s reload`
6. 启动Gunicorn：`gunicorn -c gunicorn.conf.py run:app`
7. 访问：http://你的服务器IP/api/students

## 接口说明
- GET /api/students：获取所有学生
- GET /api/students/{id}：获取单个学生
- POST /api/students：添加学生（JSON参数：name, age, gender, major）
- PUT /api/students/{id}：修改学生
- DELETE /api/students/{id}：删除学生