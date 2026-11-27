# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 11:10
# @Author  : XW
# @File    : test_runner.py
import logging

import jsonpath
import pytest

from jinja2 import Template

from config.config import BASE_URL, EXCEL_FILE_PATH, SHEET_NAME
from utils.allure_utils import allure_init
from utils.analyse_case import analyse_case
from utils.asserts import http_assert, jdbc_assert
from utils.excel_utils import read_excel
from utils.extractor import json_extractor, jdbc_extractor
from utils.send_request import send_http_request


class TestRunner:
    # 读测试用例中的全部内容，用属性保存，参数分别为config中数据文件地址和excel数据表名
    data = read_excel(EXCEL_FILE_PATH, SHEET_NAME)
    # 提取后的数据需要一个全局属性来保存，用字典保存
    all_data = {}

    @pytest.mark.parametrize('case', data)
    def test_case(self, case):
        # 引用全局变量进测试函数
        all_data = self.all_data
        # 模板渲染：把 case 里的 {{TOKEN}} 之类占位符替换成上一条用例提取到的值
        case = eval(Template(str(case)).render(all_data))

        # 初始化allure报告
        allure_init(case)

        # 测试用例描述信息日志
        logging.info(f"0.用例ID:{case['id']} -- 模块:{case['feature']} -- 场景:{case['story']} -- 标题:{case['title']}")
        # 核心步骤1:解析请求数据
        request_data = analyse_case(case, BASE_URL)

        # 核心步骤2:发起请求，得到响应结果
        res = send_http_request(**request_data)

        # 核心步骤3:处理断言
        # http响应断言
        http_assert(case, res)
        # 数据库断言
        jdbc_assert(case)

        # 核心步骤4:提取
        # json提取
        json_extractor(case, res, all_data)
        # 数据库提取
        jdbc_extractor(case, all_data)
