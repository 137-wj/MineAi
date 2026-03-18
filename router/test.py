from fastapi import Request
from config.config import logger
from config.request.request import process_data
from router.router import router
from service.test import user_test


@router.get("/users/", tags=["users"])
@process_data
def read_users(request:Request,):
    logger.info("11111111111111")
    return [{"username": "Foo"}, {"username": "Bar"}]

@router.get("/users/me", tags=["users"])
@process_data
def read_user_me(request:Request,):
    logger.info("222222222222222")
    return {"username": "fakecurrentuser"}


@router.get("/users/all", tags=["users"])
@process_data
def query_all_uc_user(request:Request,):
    return  user_test.query_all_uc_user()