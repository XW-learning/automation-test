# -*- coding: utf-8 -*-
# @Time    : 2026/10/31 13:09
# @Author  : XW
# @File    : asserts.py
import logging

import allure
import jsonpath

from utils.send_request import send_jdbc_request


@allure.step('3.http响应断言')
def http_assert(case, res, index=0):
    if case['check']:
        result = jsonpath.jsonpath(res.json(), case['check'])[index]
        logging.info(f"3.1-HTTP响应断言结果:实际结果({result}) == 预期结果({case['expected']})")
        assert result == case['expected']
    else:
        logging.info(f"3.2-HTTP响应断言结果:预期结果({case['expected']}) IN 实际结果({res.text})")
        assert case['expected'] in res.text


def jdbc_assert(case):
    # 判断excel表中sql语句字段和sql期待结果都有的情况下才断言
    if case['sql_check'] and case['sql_expected']:
        # allure.step()使用在函数内部的情况，当条件成立才执行
        with allure.step('3.jdbc响应断言'):
            result = send_jdbc_request(case['sql_check'])
            logging.info(f"3.JDBC响应断言结果:实际结果({result}) IN 预期结果({case['sql_expected']})")
            assert result == case['sql_expected']
