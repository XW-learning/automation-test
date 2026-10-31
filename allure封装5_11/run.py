# -*- coding: utf-8 -*-
# @Time    : 2026/10/22 17:55
# @Author  : XW
# @File    : run.py
import os

import pytest

if __name__ == '__main__':
    pytest.main(['-vs', './testcases/test_runner.py', '--alluredir', './report/json_report', '--clean-alluredir'])
    os.system('allure generate ./report/json_report -o ./report/html_report.html --clean')