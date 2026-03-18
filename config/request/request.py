import time
import json
import asyncio
import logging
from functools import wraps
from typing import Callable, Any

from fastapi import Request
from fastapi.responses import JSONResponse

from config.config import logger
from util.result_data import ResultData


def process_data(target: Callable) -> Callable:
    """
    FastAPI 统一响应与日志装饰器
    要求被装饰的视图函数必须包含一个名为 request 或类型为 Request 的参数
    """
    @wraps(target)
    async def wrapper(*args, **kwargs) -> JSONResponse:
        # ---------- 获取 Request 对象 ----------
        request = kwargs.get("request")
        if request is None:
            # 尝试从位置参数中查找 Request 实例
            for arg in args:
                if isinstance(arg, Request):
                    request = arg
                    break
        if request is None:
            raise ValueError(
                "The decorated function must have a 'request: Request' parameter"
            )

        # ---------- 收集请求日志 ----------
        log_data = {
            "content_type": request.headers.get("content-type", ""),
            "method": request.method,
            "query_params": dict(request.query_params),
            "body_params": {},
            "response": {},
        }

        # ---------- 解析请求体 ----------
        content_type = request.headers.get("content-type", "").lower()
        body_params = {}
        try:
            if "application/json" in content_type:
                body_params = await request.json()
            elif "application/x-www-form-urlencoded" in content_type or "multipart/form-data" in content_type:
                form = await request.form()
                body_params = dict(form)
            else:
                body = await request.body()
                if body:
                    # 尝试解码为字符串，失败则保留字节表示
                    try:
                        body_params = body.decode("utf-8", errors="ignore")
                    except UnicodeDecodeError:
                        body_params = str(body)
        except Exception as e:
            body_params = {"error": f"Failed to parse body: {str(e)}"}
        log_data["body_params"] = body_params
        start = time.time()
        ret = None
        try:
            # ---------- 执行目标视图函数（兼容同步/异步） ----------
            if asyncio.iscoroutinefunction(target):
                result = await target(*args, **kwargs)
            else:
                result = target(*args, **kwargs)

            ret = ResultData.ok(data=result)
            log_data["response"] = ret

        except Exception as e:
            logger.exception("Unhandled exception in view")
            ret = ResultData.error(data=str(e))   # 将异常转为字符串以避免序列化问题
            log_data["response"] = ret

        finally:
            # ---------- 构建统一 JSON 响应 ----------
            # 使用 default=str 处理无法直接序列化的对象（如 datetime）
            response_content = json.dumps(ret, ensure_ascii=False, default=str)
            response = JSONResponse(
                content=json.loads(response_content),
                media_type="application/json;charset=utf-8"
            )

            # ---------- 记录请求耗时与日志 ----------
            end = time.time()
            times = f"{(end - start):.3f} Seconds"

            log_msg = (
                "\n================================= request start ====================================\n"
                f"===> {log_data['method']} : {str(request.url.path)} from ip : ( {request.client.host if request.client else ""} )\n"
                f"{json.dumps(log_data, ensure_ascii=False, indent=2)}\n"
                f"<=== {log_data['method']} : {str(request.url.path)}  ( {times} )\n"
                "================================= request end ====================================\n"
            )
            logger.info(log_msg)

        return response

    return wrapper