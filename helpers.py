import urllib.request
import json
import re
import os

base = os.environ.get("REGGIE_BASE", "http://localhost:8080")

def 发码_拿会话(路径 , 请求体):
    body = json.dumps(请求体).encode("utf-8")
    req = urllib.request.Request(base + 路径 , data=body , method="POST")
    req.add_header("Content-Type" , "application/json")
    
    with urllib.request.urlopen(req , timeout=5) as resp:
        return resp.headers['Set-Cookie'].split(';')[0]


def 读日志(路径):
    """按 BOM 判断编码后读出全文"""
    原始 = open(路径, "rb").read()          # 先拿字节，不解码

    if 原始[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return 原始.decode("utf-16")        # UTF-16（带 BOM）

    if 原始[:3] == b"\xef\xbb\xbf":
        return 原始.decode("utf-8-sig")     # UTF-8 带 BOM

    try:
        return 原始.decode("utf-8")         # 先试 UTF-8
    except UnicodeDecodeError:
        return 原始.decode("gbk", errors="ignore")   # 不行就按 GBK



# def 取最新验证码(日志路径):
def 取最新验证码(日志):
    # 日志 = json.loads(日志)
    全部 = re.findall(r"code=(\d{4})",日志)
    # return 全部
    return 全部[-1]


def 登入(路径 , 请求体 , 会话id):
    body = json.dumps(请求体).encode("utf-8")
    req = urllib.request.Request(base + 路径 , data=body , method="POST")
    req.add_header("Content-Type" , "application/json")
    req.add_header("Cookie" , 会话id)

    with urllib.request.urlopen(req , timeout=5) as resp:
    #    状态码 = resp.status
    #    响应 = resp.read() 
        return resp.status , json.loads(resp.read().decode("utf-8")) 


def 带会话GET(路径 , 会话id):
    req = urllib.request.Request(base + 路径 , method="GET")
    req.add_header("Cookie" , 会话id)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as 错误:
        原文 = 错误.read().decode("utf-8", "ignore")
        try:
            return 错误.code, json.loads(原文)
        except json.JSONDecodeError:
            return 错误.code, 原文


def 带会话DELETE(路径 , 会话id):
    req = urllib.request.Request(base + 路径 ,  method="DELETE")
    req.add_header("Cookie" , 会话id)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as 错误:
        原文 = 错误.read().decode("utf-8", "ignore")
        try:
            return 错误.code, json.loads(原文)
        except json.JSONDecodeError:
            return 错误.code, 原文

def 带会话POST(路径 , 响应体 , 会话id):
    body = json.dumps(响应体).encode("utf-8")
    req = urllib.request.Request(base + 路径 , data=body , method="POST")
    req.add_header("Content-Type","application/json")
    req.add_header("Cookie" , 会话id)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as 错误:
        原文 = 错误.read().decode("utf-8", "ignore")
        try:
            return 错误.code, json.loads(原文)
        except json.JSONDecodeError:
            return 错误.code, 原文