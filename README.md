## 关于该项目

该项目为对我瑞吉外卖的接口的自动化测试，包含conftest.py、helpers.py、tests文件夹、pytest.ini、report.html、README.md

本轮测试共收获10条缺陷，其中P1为3条

- [缺陷报告](docs/缺陷报告.md)（10 条）

产出 12 条接口测试用例，覆盖购物车、分类、地址簿三个模块。

- [接口用例表](docs/接口用例表.md)（12 条）

使用了pytest、urllib、pytest-html

产出report.html可以直接查看测试用例结果

## 如何运行

1. **起后端**：cd 到 reggie，java -jar target\reggie-1.0-SNAPSHOT.jar --server.port=8080 > app.log 2>&1

2. **配两个环境变量（REGGIE_LOG需自己填写地址，REGGIE_BASE可选填）**：

   | 变量          | 是否必须 | 说明                                                   |
   | ------------- | -------- | ------------------------------------------------------ |
   | `REGGIE_LOG`  | **必须** | reggie 的 app.log 完整路径。没有默认值，不设会直接报错 |
   | `REGGIE_BASE` | 可选     | 后端地址，默认 `http://localhost:8080`                 |

   **CMD**（永久生效，设完要开新窗口）：

   ```cmd
   :: 永久生效，设完需新开一个终端
   setx REGGIE_LOG "D:\chapter10\reggie\app.log"
   :: 仅当前窗口有效，临时用
   set REGGIE_LOG=D:\chapter10\reggie\app.log   setx REGGIE_LOG "D:\chapter10\reggie\app.log"
   ```

   **PowerShell **设置方式（仅当前窗口有效）：

   ```powershell
   $env:REGGIE_LOG = "D:\chapter10\reggie\app.log"
   ```

   

3. **依赖**：Python 3.12.7 + pytest + pytest-html

4. **运行**：根目录敲 pytest，预期 5 passed, 3 xfailed

```
PowerShell 中的设置方式：
$env:REGGIE_LOG  = "D:\chapter10\reggie\app.log"
$env:REGGIE_BASE = "http://localhost:8080"
```



## 测了什么

### 8条用例  --- 预期结果： 5 passed 、3 xfailed

（xfail以便标记该错误，此测试函数错误为故意设计跟踪，后续修复后提示错误已修复）

#### 加购物车 - （添加异常价菜品进入购物车）xfailed

对应**缺陷9**：[购物车] 添加购物车未校验菜品存在性与价格，客户端可传入任意 dishId 与金额

#### 加购物车_不存在的菜品应该被拒绝 - （添加不存在的菜品进入购物车）xfailed

对应**缺陷9**：[购物车] 添加购物车未校验菜品存在性与价格，客户端可传入任意 dishId 与金额

#### 减购物车_购物车为空 - （对着空购物车减菜品）xfailed

对应**缺陷7**：[购物车] 购物车中无此商品时调用减数量接口，返回 HTTP 500

### 测试的接口

获取分类列表（/category/list）

清除购物车（/shoppingCart/clean）

购物车列表（/shoppingCart/list）

添加购物车（/shoppingCart/add）

减少购物车（/shoppingCart/sub）

### 测试的用例

未登录调GET - （未登入调GET获取分类列表）

购物车列表 - （获取购物车检查是否清空）

购物车清空 - （清空购物车并检查是否为空）

加购物车 - （添加正常价菜品进入购物车）

加购物车 - （添加异常价菜品进入购物车）xfailed

加购物车_不存在的菜品应该被拒绝 - （添加不存在的菜品进入购物车）xfailed

减购物车 -（购物车中添加两件菜品后减去一件）

减购物车_购物车为空 - （对着空购物车减菜品）xfailed

```cmd
在项目代码shoppingCartController：96行前加入对CartServiceOne的判空if语句
添加判空语句后，“减购物车_购物车为空”的测试用例从原本xfailed变为xpass。8条自动化用例从原本
================================================= test session starts =================================================
platform win32 -- Python 3.12.7, pytest-9.0.3, pluggy-1.6.0
rootdir: C:\Users\YaLan\Desktop\地图\软件测试学习\瑞吉外卖接口自动化
configfile: pytest.ini
testpaths: tests
plugins: html-4.2.0, metadata-3.1.1, anyio-4.2.0
collected 8 items

tests\test_未登录.py .                                                                                           [ 12%]
tests\test_购物车.py ...xx.x                                                                                     [100%]

============================================ 5 passed, 3 xfailed in 2.02s =============================================
```

变为

```cmd
================================================= test session starts =================================================
platform win32 -- Python 3.12.7, pytest-9.0.3, pluggy-1.6.0
rootdir: C:\Users\YaLan\Desktop\地图\软件测试学习\瑞吉外卖接口自动化
configfile: pytest.ini
testpaths: tests
plugins: html-4.2.0, metadata-3.1.1, anyio-4.2.0
collected 8 items

tests\test_未登录.py .                                                                                           [ 12%]
tests\test_购物车.py ...xx.F                                                                                     [100%]

====================================================== FAILURES =======================================================
___________________________________________________ test_减购物车_购物车为空 ___________________________________________________
[XPASS(strict)] 缺陷7:空车减菜返回 500
=============================================== short test summary info ===============================================
FAILED tests/test_购物车.py::test_减购物车_购物车为空 - [XPASS(strict)] 缺陷7:空车减菜返回 500
======================================= 1 failed, 5 passed, 2 xfailed in 2.05s ========================================
```

**「怎么单独跑一条测试」**

指定电脑中带pytest的python版本，-m 运行pytest模块，后输入运行的详细测试用例地址即可单独运行。

```
例：
D:\anaconda3\python.exe -m pytest "tests/test_购物车.py::test_减购物车" -v
```

实际输出结果：

```cmd
瑞吉外卖接口自动化>D:\anaconda3\python.exe -m pytest "tests/test_购物车.py::test_减购物车" -v
================================================= test session starts =================================================
platform win32 -- Python 3.12.7, pytest-9.0.3, pluggy-1.6.0 -- D:\anaconda3\python.exe
cachedir: .pytest_cache
metadata: {'Python': '3.12.7', 'Platform': 'Windows-11-10.0.26300-SP0', 'Packages': {'pytest': '9.0.3', 'pluggy': '1.6.0'}, 'Plugins': {'html': '4.2.0', 'metadata': '3.1.1', 'anyio': '4.2.0'}}
rootdir: C:\Users\YaLan\Desktop\地图\软件测试学习\瑞吉外卖接口自动化
configfile: pytest.ini
plugins: html-4.2.0, metadata-3.1.1, anyio-4.2.0
collected 1 item

tests/test_购物车.py::test_减购物车 PASSED                                                                       [100%]

================================================== 1 passed in 1.67s ==================================================
```

（由于它没有依赖别的用例给它留数据——已登入会话 + 干净购物车 这两个 fixture 自己把登录和清空购物车做了，所以任何一条单拎出来都能跑）

```cmd
-k进行子串匹配，会获取带有“减购物车”字符串的测试

D:\anaconda3\python.exe -m pytest -k "减购物车" -v

输出：
接口自动化>D:\anaconda3\python.exe -m pytest -k "减购物车" -v
================================================= test session starts =================================================
platform win32 -- Python 3.12.7, pytest-9.0.3, pluggy-1.6.0 -- D:\anaconda3\python.exe
cachedir: .pytest_cache
metadata: {'Python': '3.12.7', 'Platform': 'Windows-11-10.0.26300-SP0', 'Packages': {'pytest': '9.0.3', 'pluggy': '1.6.0'}, 'Plugins': {'html': '4.2.0', 'metadata': '3.1.1', 'anyio': '4.2.0'}}
rootdir: C:\Users\YaLan\Desktop\地图\软件测试学习\瑞吉外卖接口自动化
configfile: pytest.ini
testpaths: tests
plugins: html-4.2.0, metadata-3.1.1, anyio-4.2.0
collected 8 items / 6 deselected / 2 selected

tests/test_购物车.py::test_减购物车 PASSED                                                                       [ 50%]
tests/test_购物车.py::test_减购物车_购物车为空 XFAIL (缺陷7:空车减菜返回 500)                                    [100%]

===================================== 1 passed, 6 deselected, 1 xfailed in 0.81s ======================================
```

