# -*- coding: utf-8 -*-
# @Time    : 2026/10/31 16:28
# @Author  : XW
# @File    : extractor.py
import logging

import allure
import jsonpath

from utils.send_request import send_jdbc_request


def json_extractor(case, res, all_data):
    if case['jsonExdata']:
        with allure.step('4.json提取'):
            # 把key和value拆开，遍历字典
            for key, value in eval(case['jsonExdata']).items():
                # jsonpath返回的是一个列表，[0]将列表中第一个元素提取出来变成字符串
                value = jsonpath.jsonpath(res.json(), value)[0]
                all_data[key] = value
            logging.info(f"4.JSON提取，根据({case['jsonExdata']})字段提取数据，此时全局变量为：({all_data})")


def jdbc_extractor(case, all_data):
    if case['sqlExdata']:
        with allure.step('4.jdbc提取'):
            for key, value in eval(case['sqlExdata']).items():
                # value重新赋值为sql查询语句的结果
                value = send_jdbc_request(value)
                # 存入全局变量
                all_data[key] = value
            logging.info(f"4.JDBC提取，根据({case['sqlExdata']})字段提取数据，此时全局变量为：({all_data})")
