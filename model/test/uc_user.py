from dataclasses import Field

from model.base import Base


class UcUser(Base):
    """
    工作流用户详情表
    """
    # 指定表名为products
    __tablename__ = "uc_user"
    # 定义主键ID列，类型字符串
    ID_: str = Field(primary_key=True,name='ID_')
    # 姓名，类型字符串
    FULLNAME_: str = Field(name='FULLNAME_')
    # 帐号，类型字符串
    ACCOUNT_: str = Field(name='ACCOUNT_')
    # 密码，类型字符串
    PASSWORD_: str = Field(name='PASSWORD_')
    # 邮箱，类型字符串
    EMAIL_: str = Field(name='EMAIL_')
    # 手机号码，类型字符串
    MOBILE_: str = Field(name='MOBILE_')
