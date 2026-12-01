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
    try:
        cur = conn.cursor()
        for sql in sqls:
            rows = cur.execute(sql)
            print(f'执行清理: {sql} -- 影响 {rows} 行')
        # 关键：pymysql 默认 autocommit=False，不 commit 的话
        # 连接关闭时未提交的事务会被 MySQL 回滚，DELETE 等于没执行
        conn.commit()
        cur.close()
    finally:
        # 无论成功失败都要把连接还回去
        conn.close()

    print('资源消耗')
