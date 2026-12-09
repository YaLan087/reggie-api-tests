## 关于该项目

该项目为对我瑞吉外卖的接口的自动化测试，包含conftest.py、helpers.py、tests文件夹、pytest.ini

本轮测试共收获9条缺陷，其中P1为3条

使用了pytest、urllib、pytest-html

产出report.html可以直接查看测试用例结果

## 如何运行

conftest.py文件中”日志 = 读日志(r"D:\chapter10\reggie\app.log")”写死了文件地址，需修改为后端程序文件对应的app.log地址

启动后端服务

cd进入reggie文件夹

终端输入

java -jar target\reggie-1.0-SNAPSHOT.jar --server.port=8080 > app.log 2>&1

Python 3.12.7 | packaged by Anaconda

进入根目录含有conftest.py、helpers.py、tests文件夹、pytest.ini

输入pytest执行测试用例

## 测了什么

### -8条用例  --- 预期结果： 5 passed 、3 xfailed

（xfail以便标记该错误，此测试函数错误为故意设计跟踪，后续修复后提示错误已修复）

#### -加购物车 - （添加异常价菜品进入购物车）xfailed

对应**缺陷9**：[购物车] 添加购物车未校验菜品存在性与价格，客户端可传入任意 dishId 与金额

#### -加购物车_不存在的菜品应该被拒绝 - （添加不存在的菜品进入购物车）xfailed

对应**缺陷9**：[购物车] 添加购物车未校验菜品存在性与价格，客户端可传入任意 dishId 与金额

#### -减购物车_购物车为空 - （对着空购物车减菜品）xfailed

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

