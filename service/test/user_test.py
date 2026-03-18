import json

from sqlalchemy import text

from config.config import db_engine
from config.db.db_transaction import DbSession, db_query_by_sql


def query_all_uc_user():
    """
    获取所有user列表
    :return: list[dict[str, Any]]
    """
    custom_sql  = 'select ID_,FULLNAME_ from uc_user'
    ret = db_query_by_sql(custom_sql)
    return ret