import urllib.request
import json
import pytest

base = "http://localhost:8080"

def 未登录调GET(路径):
    req = urllib.request.Request(base + 路径 , method="GET")
    with urllib.request.urlopen(req , timeout=5) as resp:
        return json.loads(resp.read().decode("utf-8"))


@pytest.mark.parametrize("路径 , 预期码 , 预期msg" , [
    ("/category/list" , 0 , "NOTLOGIN"),
] , ids=["未登入取分类"])

def test_未登入(路径 , 预期码 , 预期msg):
    响应 = 未登录调GET(路径)
    
    assert 响应['code'] == 预期码 , f"code应该为0,实际为{响应['code']}"
    assert 响应['msg'] == 预期msg , f"msg应该为NOTLOGIN,实际为{响应['msg']}"