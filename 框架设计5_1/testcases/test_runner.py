# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 11:10
# @Author  : XW
# @File    : test_runner26.py
import logging
import pytest
import requests

from 框架设计5_1.utils.excel_utils import read_excel

b_url = 'http://192.168.10.131:8888/api/private/v1'

class TestRunner:

    # 读数据，自定义的工具函数传入来给你个参数，文件地址和excel表sheet表名
    data = read_excel('./data/test_data.xlsx', 'Sheet1')

    @pytest.mark.parametrize('case', data)
    def test_case(self, case):
        logging.info(case)
        method = case['method']
        url = b_url + case['path']
        headers = eval(case['headers']) if isinstance(case['headers'], str) else None
        params = eval(case['params']) if isinstance(case['params'], str) else None
        data = eval(case['data']) if isinstance(case['data'], str) else None
        json = eval(case['json']) if isinstance(case['json'], str) else None
        files = eval(case['files']) if isinstance(case['files'], str) else None
        expected = case['expected']

        request_data = {
            'method': method,
            'url': url,
            'headers': headers,
            'params': params,
            'data': data,
            'json': json,
            'files': files,
        }
        # 发起请求
        res = requests.request(**request_data)
        # 断言
        assert res.json()['meta']['msg'] == expected