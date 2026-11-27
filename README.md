# 接口自动化测试框架（automation-test）

一个基于 **Python + Pytest + Allure** 的数据驱动接口自动化框架，代码全部在 [`api_test_framework/`](api_test_framework/) 目录下。

| 想看什么 | 去哪 |
|---|---|
| 框架怎么用、Excel 19 个字段各是什么意思、执行流程 | [api_test_framework/README.md](api_test_framework/README.md) |
| 直接跑起来 | 见下方快速开始 |
| 示例用例表 | [api_test_framework/data/test_data_all.xlsx](api_test_framework/data/test_data_all.xlsx) |

## 快速开始

```bash
cd api_test_framework
pip install -r requirements.txt

# 复制一份配置，填自己的环境（这个文件不进 git）
copy config\config.py config\local_config.py

python run.py
```

> ⚠️ `pytest` 必须在 `api_test_framework/` 目录里执行，**不要**在仓库根目录跑。
> 根目录还留着本地学习用的过程目录（`框架设计5_1` ~ `抽取配置信息_添加日志_夹具5_16`），
> 在根目录跑会把它们里面的 `test_*.py` 一起收进来。
