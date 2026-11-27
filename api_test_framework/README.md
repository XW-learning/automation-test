# 接口自动化测试框架（Python + Pytest + Allure）

一个**数据驱动**的接口自动化测试框架：用例写在 Excel 里，代码只负责「解析 → 发请求 → 断言 → 提取」四件事。
支持 HTTP 请求、JSONPath 断言、数据库（MySQL）断言、跨用例传参、Allure 报告和日志落盘。

---

## 一、它能干什么

| 能力 | 实现方式 |
|---|---|
| 用例与代码分离 | Excel 一行 = 一条用例，改用例不用改代码 |
| 多模块分组执行 | `feature` / `story` 映射到 Allure 的模块、场景 |
| 请求参数灵活构造 | `headers` / `params` / `data` / `json` / `files` 五个字段分别承载 |
| 响应断言 | 优先 JSONPath 精确断言，配不了就走全文本包含断言 |
| 数据库断言 | 用 SQL 查库，和预期值比对，验证数据真的落了库 |
| 用例间传参 | JSONPath 提取 / SQL 提取结果存进全局变量，下一条用 `{{变量名}}` 引用 |
| 报告与日志 | Allure 可视化报告 + `log/test.log` 全量日志 |
| 环境清理 | `conftest.py` 里 session 级夹具，跑完统一删测试数据 |

---

## 二、目录结构

```
api_test_framework/                 # 框架根目录（仓库根下的这个子目录）
├── config/
│   ├── __init__.py
│   ├── config.py                    # 示例配置：环境地址、用例文件路径、数据库连接
│   └── local_config.py              # 真实配置（本地私有，已被 .gitignore 屏蔽，不进仓库）
├── data/
│   └── test_data_all.xlsx           # 用例数据源（示例文件只保留表头）
├── file/
│   └── 示例图片.png                  # 上传接口的文件参数示例
├── log/
│   └── .gitkeep                     # 日志输出目录（test.log 运行时生成）
├── report/
│   └── .gitkeep                     # 报告输出目录（json_report / html_report 运行时生成）
├── testcases/
│   ├── __init__.py
│   └── test_runner.py               # 唯一的测试入口，按 Excel 数据参数化
├── utils/
│   ├── __init__.py
│   ├── allure_utils.py              # 初始化 Allure 的 feature/story/title
│   ├── analyse_case.py              # 步骤1：把一行 Excel 解析成 requests 参数
│   ├── asserts.py                   # 步骤3：HTTP 断言 + 数据库断言
│   ├── excel_utils.py               # 读 Excel，过滤 is_true
│   ├── extractor.py                 # 步骤4：JSON 提取 + SQL 提取
│   └── send_request.py              # 步骤2：发 HTTP 请求 / 查数据库
├── conftest.py                      # 胶水文件：全局夹具 + 路径兜底
├── pytest.ini                       # 日志格式、只收集 testcases 目录
├── requirements.txt
├── README.md
└── run.py                           # 一键入口：跑用例 + 生成报告
```

> 为什么要这么分：`config` 放易变的配置，`utils` 放可复用的能力，`testcases` 只负责编排流程。
> 以后接入新项目，改 `config.py` 的 `BASE_URL`、数据库和 Excel 路径就行，`utils` 一行不用动。

---

## 三、快速开始

> 下面所有命令都在 `api_test_framework/` 目录里执行，先 `cd` 进去：
>
> ```bash
> cd api_test_framework
> ```
>
> 不要在仓库根目录跑 `pytest`——根目录还留着本地学习用的过程目录（`框架设计5_1` ~ `抽取配置信息_添加日志_夹具5_16`），
> 在根目录跑会把它们里面的 `test_*.py` 一起收进来。

### 1. 环境准备

- Python 3.8+
- MySQL（用例里配了数据库断言/提取才需要）
- [Allure 命令行工具](https://docs.qameta.io/allure/)（不装的话只能生成 `report/json_report` 原始数据，看不到 html）

```bash
pip install -r requirements.txt
```

### 2. 配置环境

配置分两层，**真实信息只留本地**：

| 文件 | 内容 | 是否进仓库 |
|---|---|---|
| `config/config.py` | 示例值（默认配置），保证 clone 下来能直接启动 | ✅ 上传 |
| `config/local_config.py` | 你的真实地址、端口、账号、密码 | ❌ 被 `.gitignore` 屏蔽 |

**做法**：复制一份 → 填真实值

```bash
# Linux / macOS
cp config/config.py config/local_config.py
# Windows PowerShell
copy config\config.py config\local_config.py
```

然后在 `local_config.py` 里改成自己的环境。同名变量会覆盖 `config.py` 的示例值：

```python
BASE_URL = 'http://192.168.10.131:8888/api/private/v1'   # 被测服务地址
EXCEL_FILE_PATH = './data/test_data_all.xlsx'            # 用例文件
SHEET_NAME = 'Sheet1'                                    # 工作表名

DB_HOST = '192.168.10.131'                               # 数据库地址
DB_PORT = 3306
DB_USER = 'root'
DB_PASSWORD = '123456'
DB_DATABASE = 'mydb'

SQL1 / SQL2 / SQL3        # 全部用例跑完后要执行的清理语句
```

> ⚠️ 仓库里的 `config.py` 是**示例值**（`127.0.0.1`、`mydb`、`123456` 这些）。
> 没有 `local_config.py` 时框架就按示例值跑，连不上你的环境是正常的。
> 只要建好 `local_config.py`，真实配置就只存在于你本地，`git status` 里看不到它，也永远不会被推上 GitHub。

### 3. 填用例

用 Excel 打开 `data/test_data_all.xlsx`，从**第 3 行**开始往下填，字段含义见下一节。
注意 `is_true` 一列必须填 `TRUE` 这条用例才会被执行，填 `FALSE` 或不填都会被跳过。

> ⚠️ 仓库里的 `test_data_all.xlsx` **只有表头、没有数据**（示例文件，不含真实用例）。
> 不填数据直接跑，pytest 会因为参数集为空而全部 skip，这是正常现象，不是报错。

### 4. 运行

```bash
# 方式一：一键跑 + 出报告（推荐）
python run.py

# 方式二：只跑用例，不生成 html
pytest -vs

# 方式三：失败即停，方便调单条
pytest -vs -x
```

> 想按模块/场景只跑一部分，**不能**直接用 `-k` 按中文筛选——用例是数据驱动的，参数化 id 默认是 `case0`、`case1`……
> 正确的做法是在 Excel 里把不想跑的用例 `is_true` 改成 `FALSE`，或者给 `@pytest.mark.parametrize` 补一个 `ids=` 参数。

`run.py` 执行完两个动作：先用 pytest 跑用例、把结果落到 `report/json_report`，再调 `allure generate` 生成 `report/html_report`。
用浏览器打开 `report/html_report/index.html` 就能看到报告。

---

## 四、Excel 用例字段说明

表格固定三部分：

| 行号 | 内容 | 谁在用 |
|---|---|---|
| 第 1 行 | 字段的**中文说明** | 给人看，代码会跳过 |
| 第 2 行 | 字段的**英文 key** | 代码读它当字典的 key |
| 第 3 行起 | 真正的用例数据 | `is_true` 为 `TRUE` 才执行 |

共 19 列，逐列说明：

| 中文名 | 字段 key | 作用 | 示例 |
|---|---|---|---|
| 编号 | `id` | 用例唯一编号，会拼进 Allure 报告标题 | `100` |
| 模块 | `feature` | 业务模块，对应 Allure 一级分组 | `登录` |
| 场景 | `story` | 具体场景，对应 Allure 二级分组 | `登录成功` |
| 标题 | `title` | 用例名称，报告里显示 | `管理员登录成功` |
| 请求方法 | `method` | HTTP 方法，大小写不敏感 | `post` |
| 请求路径 | `path` | 会拼在 `BASE_URL` 后面；支持 `{{变量}}` | `/users/{{XWID}}/state/true` |
| 请求头 | `headers` | **字典字符串**，如 `{'Authorization':'{{TOKEN}}'}` | `{'Authorization': '{{TOKEN}}'}` |
| url参数 | `params` | GET 查询参数，字典字符串 | `{'pagenum': 1, 'pagesize': 1}` |
| data参数 | `data` | 表单（`application/x-www-form-urlencoded`），字典字符串 | `{'username':'admin','password':'123456'}` |
| json参数 | `json` | JSON 请求体，字典字符串 | `{'roleName':'大boss'}` |
| 文件参数 | `files` | 文件上传，元组字符串，**需要 `open()` 才能构造** | `{'file': ('示例图片.png', open('./file/示例图片.png','rb'), 'png')}` |
| 校验字段 | `check` | JSONPath 表达式，取到值后和 `expected` 精确比对；**为空则退化成全文包含断言** | `$..msg` |
| 预期结果 | `expected` | 期望值（字符串） | `登录成功` |
| 数据库校验内容 | `sql_check` | 查库 SQL，取第一行第一列；和 `sql_expected` 同时非空才执行 | `select mg_name from sp_manager where mg_name = 'admin'` |
| 数据库预期结果 | `sql_expected` | 数据库里期望查到的值 | `admin` |
| json提取 | `jsonExdata` | **字典字符串**：key=全局变量名，value=JSONPath。提取结果供后续用例用 | `{'TOKEN': '$..token'}` |
| 正则提取器 | `regexExdata` | **预留字段**，当前版本代码还没实现，留空即可 | — |
| sql提取 | `sqlExdata` | **字典字符串**：key=全局变量名，value=SQL 语句 | `{'ADMIN_NAME': "select mg_name from sp_manager where mg_name = 'admin'"}` |
| 是否执行 | `is_true` | 只有 `TRUE` 才执行，`FALSE`/空 跳过 | `TRUE` |

### 一行完整示例

| 字段 | 值 |
|---|---|
| id | `100` |
| feature | `登录` |
| story | `登录成功` |
| title | `管理员登录成功` |
| method | `post` |
| path | `/login` |
| data | `{'username':'admin','password':'123456'}` |
| check | `$..msg` |
| expected | `登录成功` |
| jsonExdata | `{'TOKEN':'$..token'}` |
| is_true | `TRUE` |

下一条用例要带 token 时，`headers` 直接写 `{'Authorization':'{{TOKEN}}'}`，框架会在执行前把 `{{TOKEN}}` 替换成上一条提取到的值。

---

## 五、执行流程

```
Excel 一行 case
      │
      ▼
① read_excel()       读取所有 is_true 的用例，交给 pytest 参数化
      │
      ▼
② 模板渲染            Jinja2 把 {{TOKEN}} 之类的占位符替换成全局变量里的真实值
      │             再 eval 回字典
      ▼
③ allure_init()       写入报告的 feature / story / title
      │
      ▼
④ analyse_case()      拼 URL、把五个参数字段转成字典，返回 requests 参数
      │
      ▼
⑤ send_http_request() requests.request(**kwargs) 发请求
      │
      ▼
⑥ http_assert()       check 有值 → JSONPath 精确断言
      │                check 为空 → expected in res.text 包含断言
      ▼
⑦ jdbc_assert()       sql_check + sql_expected 同时有值 → 查库比对
      │
      ▼
⑧ json_extractor()    jsonExdata 里的 JSONPath 结果写进全局变量 all_data
⑨ jdbc_extractor()    sqlExdata 里的 SQL 结果写进全局变量 all_data
      │
      ▼
   下一条 case 用 all_data 渲染
      │
      ▼
   全部跑完 → conftest 的 session 夹具执行 SQL1~SQL3 清理数据
```

---

## 六、日志

日志配置在 `pytest.ini`，同时输出到命令行和 `log/test.log`：

```
2026-11-07 15:00:01 send_request.py    [函数:send_http_request  ] [行号:22] INFO -- 2.发送HTTP请求, 响应文本{...}
```

日志按执行顺序编号（0~4），方便在报告里定位每一步：

| 编号 | 内容 |
|---|---|
| 0 | 用例的描述信息（ID / 模块 / 场景 / 标题） |
| 1 | 解析后的请求数据 |
| 2 | HTTP 响应文本 |
| 3 | 断言的实际结果 vs 预期结果 |
| 4 | JSON / JDBC 提取后的全局变量快照 |

`log/test.log` 会一直追加。想让它进仓库的话改 `.gitignore` 里的 `log/*`；建议别传，越滚越大。

---

## 七、约定与注意事项

1. **第 2 行必须是英文 key**，且列名一个都不能改、不能少——代码是按 key 取值的，少一列就 `KeyError`。
2. **所有字典类字段都用字符串写**（`{'k':'v'}` 这种单引号字典），代码里用 `eval` 转回真字典。
   写中文值没问题，但要注意 Excel 里别让它自动变成日期/数字格式。
3. **`is_true` 必须是布尔 `TRUE`**，写成字符串 `"TRUE"` 在 openpyxl 里读出来还是 `True`，但手打空格会变文本导致判断失败。
4. **`files` 字段里的中文文件名**：文件在本地叫 `示例图片.png` 没问题，但 multipart 上传时 `filename` 用中文，部分服务端会解析成乱码。
   建议元组第一项写英文（如 `('example.png', open('./file/示例图片.png','rb'), 'png')`），第一项是「传给服务端的文件名」，第二项才是本地路径。
5. **用例之间有强依赖**：`101` 依赖 `100` 提取的 TOKEN，`103` 依赖 `102` 提取的 XWID。
   所以这些用例必须**按顺序执行**，且 `is_true` 要一起打开，单独跑某一条会因变量不存在而报错。
6. **`eval` 的安全提示**：`eval` 能执行任意代码，`files` 字段还依赖它执行 `open()`。用例表只由自己维护时没问题；
   如果以后要让别人提交用例，建议改成「只允许 `ast.literal_eval` + 单独处理 files」的白名单方案。
7. **数据库相关字段留空即可**：不填 `sql_check` / `sql_expected` / `sqlExdata`，框架会自动跳过数据库相关步骤，不需要 MySQL 也能跑纯 HTTP 用例。
   但 `conftest.py` 的后置清理是无条件连数据库的，没有数据库环境时记得把 `SQL1~SQL3` 对应的清理逻辑注释掉。
8. **换环境只改 `config/local_config.py`**，别去动 `config/config.py`——后者是给别人的示例，改了就会被提交上去。
   `local_config.py` 不在版本控制里，`git pull` 不会覆盖它，也不用担心真实地址泄露。

---

## 八、扩展方向

- **多环境切换**：把 `BASE_URL` 和数据库配置挪到 `config/dev.ini` / `config/test.ini`，用 `pytest --env=test` 选择。
- **失败重跑**：加 `pytest-rerunfailures`，`pytest --reruns 2`。
- **并发执行**：加 `pytest-xdist`，`pytest -n 4`（注意用例间的传参依赖，需按模块分组）。
- **正则提取**：补上 `regexExdata` 的 `re.search` 实现，和 `jsonExdata` 保持同一套写法。
- **CI/CD**：在 Jenkins / GitHub Actions 里执行 `python run.py`，把 `report/html_report` 作为构建产物归档。
