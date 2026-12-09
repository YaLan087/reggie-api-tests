import pytest

from helpers import 带会话GET , 带会话DELETE , 带会话POST


def test_购物车列表(干净购物车):
    状态码 , 响应 = 带会话GET("/shoppingCart/list" , 干净购物车)

    assert 状态码 == 200 , f"HTTP 状态码应该为200,实际为{状态码}"
    assert 响应['code'] == 1 , f"应该已登入(code = 1),实际为{响应}"

def test_购物车清空(干净购物车):
    状态码, 响应 = 带会话DELETE("/shoppingCart/clean", 干净购物车)
    assert 响应['code'] == 1 , f"code应该为1,实际为{响应}"
    assert 响应['data'] == "清空购物车成功" , f"data应该为空,实际为{响应['data']}"

@pytest.mark.parametrize("菜品id , 价格 , 预期价格" ,[
    ("5001" , 38.0 , 38.0),
    pytest.param("5001" , 0.01 , 38.0 , marks=pytest.mark.xfail(reason="后端不查 dish 表")),
] ,ids=["正常价" , "异常价"])

def test_加购物车(干净购物车 , 菜品id , 价格 , 预期价格):
    状态码, 响应 = 带会话POST("/shoppingCart/add" , {"name":"鱼香肉丝","dishId":菜品id,"amount":价格,"image":"test.png","dishFlavor":"微辣"} , 干净购物车)
    数据 = 响应['data']
    assert 数据['name'] == "鱼香肉丝" , f"名字不对，实际 {数据}"
    assert 数据['dishId'] == "5001" , f"dishId 应该是字符串 '5001'，实际 {数据['dishId']}"
    assert 数据['amount'] == 预期价格 , f"金额应该为{预期价格}，实际 {数据['amount']}"
    assert 数据['number'] == 1, f"购物车清空后加一件,number 应该是 1,实际 {数据['number']}"

@pytest.mark.xfail(reason = "缺陷9:添加购物车未校验菜品存在性")
def test_加购物车_不存在的菜品应该被拒绝(干净购物车):
    状态码, 响应 = 带会话POST("/shoppingCart/add",
        {"name":"鱼香肉丝","dishId":9999,"amount":1.0,"image":"t.png","dishFlavor":"微辣"},
        干净购物车)
    assert 状态码 == 400, f"菜品不存在应该被拒绝，实际 HTTP {状态码}，返回 {响应}"

def test_减购物车(干净购物车):
    #添加前置菜品数量为2
    带会话POST("/shoppingCart/add" , {"name":"鱼香肉丝","dishId":"5001","amount":38.0, "number":1 ,"image":"test.png","dishFlavor":"微辣"} , 干净购物车)
    状态码, 响应 = 带会话POST("/shoppingCart/add" , {"name":"鱼香肉丝","dishId":"5001","amount":38.0, "number":1 ,"image":"test.png","dishFlavor":"微辣"} , 干净购物车)
    数据 = 响应['data']
    print(数据)
    assert 数据['number'] == 2 , f"菜品数量应该为2,实际数量为{数据['number']}"
    #减一件菜品
    状态码, 响应 = 带会话POST("/shoppingCart/sub" , {"dishId":"5001"} , 干净购物车)
    数据 = 响应['data']
    print(数据)
    assert 数据['number'] == 1 , f"减完菜品后数量应该为1,实际为{数据['number']}"

@pytest.mark.xfail(reason="缺陷7:空车减菜返回 500")
def test_减购物车_购物车为空(干净购物车):
    #空购物车的前置下 尝试减菜品
    状态码 , 响应 = 带会话POST("/shoppingCart/sub" , {"dishId":"5001"} , 干净购物车)
    assert 状态码 == 200, f"购物车无此菜品时应正常返回，实际 HTTP {状态码}，返回 {响应}"
    assert 响应['code'] == 0, f"应提示购物车中无此商品，实际 code={响应.get('code')}"