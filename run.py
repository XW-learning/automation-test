# -*- coding: utf-8 -*-
# @Time    : 2026/10/22 17:55
# @Author  : XW
# @File    : run.py
# 一键入口：跑用例 -> 生成 allure 原始数据 -> 渲染 html 报告
import os
import sys

import pytest

if __name__ == '__main__':
    # 保证在任意路径下执行 python run.py 都能找到项目根目录
    ROOT = os.path.dirname(os.path.abspath(__file__))
    os.chdir(ROOT)
    sys.path.insert(0, ROOT)

    pytest.main(['-vs', './testcases/test_runner.py', '--alluredir', './report/json_report', '--clean-alluredir'])
    os.system('allure generate ./report/json_report -o ./report/html_report --clean')
