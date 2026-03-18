# 定义基础模型类，所有ORM模型都要继承自Base
from sqlmodel import SQLModel


class Base(SQLModel, table=True):
    pass

