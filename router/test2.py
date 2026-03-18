import time
from fastapi import Request
from config.request.request import process_data
from router.router import router


@router.get("/wangjie")
@process_data
def root(request:Request) -> dict:
    # 同步操作会阻塞整个应用
    num: int = 1
    while num < 10:
        time.sleep(1)
        num += 1
        print(f"num: {num}")

    return {"message": "Hello World"}


@router.get("/hello/{name}")
@process_data
def say_hello(request:Request,name: str,msg:str) -> dict:
    return {"message": f"Hello {name}"}
