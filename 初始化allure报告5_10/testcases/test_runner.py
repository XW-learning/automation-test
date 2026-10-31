# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 11:10
# @Author  : XW
# @File    : test_runner26.py
import logging

import allure
import jsonpath
import pymysql
import pytest
import requests
from jinja2 import Template

from 初始化allure报告5_10.utils.excel_utils import read_excel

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
        all_data = self.all_data
        # print('\n 全局变量all_data：', all_data)
        case = eval(Template(str(case)).render(all_data))

        # 初始化allure报告，动态设置模块名称
        allure.dynamic.feature(case['feature'])
        allure.dynamic.story(case['story'])
        # allure.dynamic.title(case['title'])
        # 优化显示格式
        allure.dynamic.title(f"ID:{case['id']} -- Title:{case['title']}")

        # print('\n 模板渲染后的case：', case)
        # 核心步骤1:解析请求数据
        # print(case)
        method = case['method']
        url = base_url + case['path']
        headers = eval(case['headers']) if isinstance(case['headers'], str) else None
        params = eval(case['params']) if isinstance(case['params'], str) else None
        data = eval(case['data']) if isinstance(case['data'], str) else None
        json = eval(case['json']) if isinstance(case['json'], str) else None
        files = eval(case['files']) if isinstance(case['files'], str) else None
        checkPath = case['check']
        expected = case['expected']
        sql_check = case['sql_check']
        sql_expected = case['sql_expected']
        # 提取器
        jsonExdata = eval(case['jsonExdata']) if isinstance(case['jsonExdata'], str) else None
        sqlExdata = eval(case['sqlExdata']) if isinstance(case['sqlExdata'], str) else None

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
        print('\n后端res响应结果：', res.text)
        # 核心步骤3:处理断言
        # assert res.json()['meta']['msg'] == expected  # low的断言
        # http响应断言
        if checkPath:
            assert jsonpath.jsonpath(res.json(), checkPath)[0]== expected
        else:
            assert expected in res.text

        # 数据库断言
        # 判断excel表中sql语句字段和sql期待结果都有的情况下才断言
        if sql_check and sql_expected:
            # 创建数据库连接
            conn = pymysql.connect(
                host='192.168.10.131',
                port=3306,
                user='root',
                password='123456',
                database='mydb',
                charset='utf8'
            )
            # 执行语句
            cur = conn.cursor()
            cur.execute(sql_check)
            sql_result = cur.fetchone()[0]
            # 关闭资源
            cur.close()
            conn.close()
            assert sql_result == sql_expected

        #核心步骤4:提取
        # json提取
        if jsonExdata:
            # 把key和value拆开，遍历字典
            for key, value in jsonExdata.items():
                value = jsonpath.jsonpath(res.json(), value)[0]
                all_data = self.all_data
                all_data[key] = value

        # 数据库提取
        if sqlExdata:
            for key, value in sqlExdata.items():
                conn = pymysql.connect(
                    host='192.168.10.131',
                    port=3306,
                    user='root',
                    password='123456',
                    database='mydb',
                    charset='utf8'
                )
                # 创建游标
                cur = conn.cursor()
                # 执行语句
                cur.execute(value)
                # 保存一个结果
                result = cur.fetchone()
                cur.close()
                conn.close()
                # value重新赋值为sql查询语句的结果
                value = result[0]
                all_data = self.all_data
                all_data[key] = value
                # print(all_data)







