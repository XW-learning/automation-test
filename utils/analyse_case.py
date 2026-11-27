# -*- coding: utf-8 -*-
# @Time    : 2026/10/31 11:31
# @Author  : XW
# @File    : analyse_case.py
import logging

import allure


@allure.step('1.解析请求数据')
def analyse_case(case, base_url):
    method = case['method']
    url = base_url + case['path']
    headers = eval(case['headers']) if isinstance(case['headers'], str) else None
    params = eval(case['params']) if isinstance(case['params'], str) else None
    data = eval(case['data']) if isinstance(case['data'], str) else None
    json = eval(case['json']) if isinstance(case['json'], str) else None
    files = eval(case['files']) if isinstance(case['files'], str) else None

    request_data = {
        'method': method,
        'url': url,
        'headers': headers,
        'params': params,
        'data': data,
        'json': json,
        'files': files,
    }

    logging.info(f"1.解析请求数据，数据为:{request_data}")
    return request_data
