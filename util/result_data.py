from __future__ import annotations
from typing import TypeVar, Generic, Optional
# 应用层返回给前端的对象

# 定义泛型变量,取代 data 属性
T = TypeVar('T')

class ResultData(Generic[T]):

    # 返回编码
    code: int = 0

    # 返回对象
    data: Optional[T] = None

    # 返回信息
    msg: str = None

    #构造方法
    def __init__(self, code: int = 0, data: Optional[T] = None, msg: str = ""):
        self.code = code
        self.data = data
        self.msg = msg

    # 成功响应构造函数
    @classmethod
    def ok(cls, code: int = 200, data: Optional[T] = None, msg: str = "操作成功") -> dict:
        return cls(code=code, data=data, msg=msg).to_dict()

    # 异常响应构造函数
    @classmethod
    def error(cls, code: int = 400, data: Optional[T] = None, msg: str = "操作失败") -> dict:
        return cls(code=code, data=data, msg=msg).to_dict()

    # 将 ResultData 转换为字典
    def to_dict(self)-> dict:
        return {
            "code": self.code,
            "data": self.data,
            "msg": self.msg
        }


