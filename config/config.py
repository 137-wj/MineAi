import logging.config
import os
from pathlib import Path
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine, Engine

# 定义项目根路径
BASE_DIR = Path(__file__).resolve().parent.parent

#加载开发环境
env_path = BASE_DIR  / '.env'
# 加载 .env 文件中的变量到环境变量（不会覆盖已有环境变量）
load_dotenv(dotenv_path= env_path,override = True)


# 日志配置
LOG_DIR = BASE_DIR / 'logs'
os.makedirs(LOG_DIR, exist_ok=True)   # 确保目录存在

LOGGING_CONFIG = {
    'version': 1,
    'formatters': {
        'default': {
            'format': '--> %(levelname)s %(asctime)s - %(name)s - %(module)s.%(funcName)s:%(lineno)d - %(message)s',
        },
    },
    'handlers': {
        'timed_file': {
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'filename': os.path.join(LOG_DIR, 'app.log'),  # 基础文件名
            'when': 'midnight',        # 每天午夜轮转
            'interval': 1,              # 间隔为1天
            'backupCount': 60,          # 保留最近60天的日志
            'encoding': 'utf-8',
            'formatter': 'default',
            'level': 'INFO',
        },
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'default',
            'level': 'INFO',
        },
    },
    'root': {
        'level': 'INFO',
        'handlers': ['timed_file', 'console'],  # 同时输出到文件和终端
    },
}

# 加载配置
logging.config.dictConfig(LOGGING_CONFIG)

# 创建日志器，通常使用 __name__ 作为名称
logger = logging.getLogger("fast-api")



# 数据库相关配置

#数据库ip
db_ip = os.environ.get('WORKFLOW_DB_IP')

#数据库端口
db_port = os.environ.get('WORKFLOW_DB_PORT')

#数据库用户名
db_user = os.environ.get('WORKFLOW_DB_USER')

#数据库密码
db_password = quote_plus(os.environ.get('WORKFLOW_DB_PASSWORD'))

#数据库名称
db_database = os.environ.get('WORKFLOW_DB_DATABASE')

#项目访问前缀
server_context_path = os.environ.get('SERVER_CONTEXT_PATH')




# 数据库 URL（示例使用 SQLite，生产环境请使用 PostgreSQL/MySQL）
DATABASE_URL = f"mysql+pymysql://{db_user}:{db_password}@{db_ip}:{db_port}/{db_database}?charset=utf8mb4"

# 数据库引擎 对于 MySQL/PostgreSQL，可配置连接池参数
db_engine:Engine = create_engine(
    DATABASE_URL,
    echo=True,  # 打印 SQL 语句（可选）
    pool_size=10,         # 连接池中保持的连接数
    max_overflow=20,     # 当连接池满后最多允许创建的额外连接数
    pool_pre_ping=True,  # 每次使用连接前检查连接是否有效，避免使用失效连接
    pool_recycle=3600,   # 连接回收时间（秒），避免长时间空闲连接被数据库断开
)
