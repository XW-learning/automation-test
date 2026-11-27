# -*- coding: utf-8 -*-
# @Time    : 2026/10/31 12:18
# @Author  : XW
# @File    : send_request.py
import logging

import allure
import pymysql
import requests

from config.config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_DATABASE, DB_CHARSET


# 两个星号这里可以解包数据，在allure报告中更好看
@allure.step('2.发送请求数据')
def send_http_request(**request_data):
    res = requests.request(**request_data)
    logging.info(f"2.发送HTTP请求, 响应文本{res.text}")
    return res


def send_jdbc_request(sql, index=0):
    # 创建数据库连接
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_DATABASE,
        charset=DB_CHARSET
    )
    # 执行语句
    cur = conn.cursor()
    cur.execute(sql)
    # 这里返回的是一个元组()
    sql_result = cur.fetchone()
    # 关闭资源
    cur.close()
    conn.close()

    return sql_result[index]
