import json
from typing import Any
from sqlmodel import Session
from sqlalchemy import text
from config.config import db_engine, logger


# 一个自定义会话事务管理类，实现自动的提交和自动回滚操作
class DbSession:

    session:Session = None

    def __init__(self,db_engine):
        self.session = Session(db_engine)

    #with的时候调用
    def __enter__(self):
        return self.session

    #with退出的时候调用
    def __exit__(self, exc_type, exc_val, exc_cb):
        try:
            if exc_type is None:
                self.session.commit()
                print("事务提交成功")
            else:
                self.session.rollback()
                print(f"发生错误:{exc_val},回滚事务")
        except Exception as e:
            try:
                self.session.rollback()
            except:
                pass
        finally:
            # 不管成功还是失败都要关闭会话
            self.session.close()


def db_query_by_sql(query_sql:str) -> list[dict[str, Any]]:
    """
    :description: 自定义sql查询结果
    :param query_sql: 自定义查询sql
    :return: 查询结果,返回 list[dict]
    """
    with DbSession(db_engine) as session:
        results = session.exec(text(query_sql)).all()
        ret_list = [dict(ret_item._mapping) for ret_item in results]
        logger.info(f'exec custom sql : {query_sql} ,result : {json.dumps(ret_list, ensure_ascii=False)}')
        return ret_list

def query_one_by_sql(query_sql:str) -> dict[str, Any]:
    """
    :description: 自定义sql查询结果查询一条
    :param query_sql: 自定义查询sql
    :return: 查询结果,返回 list[dict]
    """
    ret_list = db_query_by_sql(query_sql)
    return ret_list[0]
