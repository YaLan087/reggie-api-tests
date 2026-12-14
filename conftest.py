import pytest
import time
import os
from helpers import 发码_拿会话 , 读日志 , 取最新验证码 , 登入 , 带会话GET , 带会话DELETE , 带会话POST



@pytest.fixture(scope="module")
def 已登入会话():
    会话id  = 发码_拿会话("/user/sendMsg" , {"phone":"13700006666"})
    日志 = 读日志(os.environ.get("REGGIE_LOG", r"D:\chapter10\reggie\app.log"))
    time.sleep(0.3)
    验证码 = 取最新验证码(日志)
    状态码 , 响应 = 登入("/user/login" , {"phone":"13700006666" , "code":验证码} , 会话id)

    assert 响应["code"] == 1, f"fixture 登录失败：{响应}"

    return 会话id

@pytest.fixture
def 干净购物车(已登入会话):
    带会话DELETE("/shoppingCart/clean", 已登入会话)
    yield 已登入会话
    带会话DELETE("/shoppingCart/clean", 已登入会话)