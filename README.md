## 关于该项目

该项目为对我瑞吉外卖的接口的自动化测试，包含conftest.py、helpers.py、tests文件夹、pytest.ini、report.html、README.md

本轮测试共收获10条缺陷，其中P1为3条

- [缺陷报告](docs/缺陷报告.md)（10 条）

产出 10 条接口测试用例，覆盖购物车、分类两个模块。

- [接口用例表](docs/接口用例表.md)（10 条）

使用了pytest、urllib、pytest-html

产出report.html可以直接查看测试用例结果

## 如何运行

1. **起后端**：cd 到 reggie，java -jar target\reggie-1.0-SNAPSHOT.jar --server.port=8080 > app.log 2>&1

2. **配两个环境变量（REGGIE_LOG需自己填写地址，REGGIE_BASE可选填）**：

   | 变量          | 是否必须 | 说明                                                   |
   | ------------- | -------- | ------------------------------------------------------ |
   | `REGGIE_LOG`  | **必须** | reggie 的 app.log 完整路径。没有默认值，不设会直接报错 |
   | `REGGIE_BASE` | 可选     | 后端地址，默认 `http://localhost:8080`                 |

   REGGIE_LOG → 需set本机的app.log 的完整路径
   REGGIE_BASE → 默认 http://localhost:8080（可选有默认）

   ```
      **CMD**（永久生效，设完要开新窗口）：
   
      setx REGGIE_LOG "D:\chapter10\reggie\app.log"
   
      **CMD**（只对当前窗口生效）：
   
      set REGGIE_LOG=D:\chapter10\reggie\app.log
   
      **PowerShell**：
   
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

