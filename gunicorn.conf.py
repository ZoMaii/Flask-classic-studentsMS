import multiprocessing

# 绑定地址和端口（和Nginx配置对应）
bind = "127.0.0.1:8000"
# 工作进程数（CPU核心数*2+1）
workers = multiprocessing.cpu_count() * 2 + 1
# 工作模式（异步）
worker_class = "gevent"
# 每个工作进程的最大并发数
worker_connections = 1000
# 超时时间
timeout = 60
# 日志配置
accesslog = "access.log"
errorlog = "error.log"
loglevel = "info"
# 进程ID文件
pidfile = "gunicorn.pid"