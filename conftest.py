# -*- coding: utf-8 -*-
# @Time    : 2026/11/7 14:59
# @Author  : XW
# @File    : conftest.py
# 胶水文件：pytest 自动加载，用来做全局夹具（前置/后置）和路径兜底
import os
import sys

# 保证从任何目录执行 pytest 都能 import 到 config / utils 包
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pymysql
import pytest

from config.config import *


@pytest.fixture(scope='session', autouse=True)
def destory_data():
    print('初始化')
    # 这里不需要初始化
    yield

    sqls = [SQL1, SQL2, SQL3]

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
    for sql in sqls:
        cur.execute(sql)

    # 关闭资源
    cur.close()
    conn.close()

    print('资源消耗')
