# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 11:10
# @Author  : XW
# @File    : test_runner26.py
import logging

import jsonpath
import pytest
import requests

from 分组执行测试用例5_2.utils.excel_utils import read_excel


base_url = 'http://192.168.10.131:8888/api/private/v1'

class TestRunner:
    # 读测试用例中的全部内容，用属性保存，这里我传两个参数，分别为数据文件地址和excel数据表名
    fileName = './data/test_data.xlsx'
    sheetName = 'Sheet1'
    data = read_excel(fileName, sheetName)

    # 提取后的数据需要一个全局属性来保存，用字典保存
    all_data = {}

    @pytest.mark.parametrize('case', data)
    def test_case(self, case):
        # 核心步骤1:解析请求数据
        method = case['method']
        url = base_url + case['path']
        headers = eval(case['headers']) if isinstance(case['headers'], str) else None
        params = eval(case['params']) if isinstance(case['params'], str) else None
        data = eval(case['data']) if isinstance(case['data'], str) else None
        json = eval(case['json']) if isinstance(case['json'], str) else None
        files = eval(case['files']) if isinstance(case['files'], str) else None
        checkPath = case['check']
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

        # 核心步骤2:发起请求，得到响应结果
        res = requests.request(**request_data)
        # 核心步骤3:处理断言
        # print("\n======== 接口真实返回的数据 ========")
        # print(res.json())
        # print("==================================\n")
        # assert res.json()['meta']['msg'] == expected  # low的断言
        if case['check']:
            assert jsonpath.jsonpath(res.json(), checkPath)[0]== expected
            print('1')
        else:
            assert expected in res.text
            print('2')
        #核心步骤4:提取