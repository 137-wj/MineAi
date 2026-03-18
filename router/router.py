from fastapi import APIRouter
#声明全局路由变量
router = APIRouter()
#导入依赖路由 测试接口
from router.test import *

#导入依赖路由 测试2接口
from router.test2 import *

