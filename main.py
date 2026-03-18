import time

import uvicorn
from fastapi import FastAPI

from config.config import *
from router.router import router
# 声明应用
app = FastAPI()
#添加全局路由
app.include_router(router = router,prefix=server_context_path)

if __name__ == '__main__':
    uvicorn.run(app, host="127.0.0.1", port=8000,log_level="info")
