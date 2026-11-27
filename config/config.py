# -*- coding: utf-8 -*-
# @Time    : 2026/10/31 16:55
# @Author  : XW
# @File    : config.py
# 全局配置：环境地址、用例文件、数据库连接。改环境只改这里。

# 环境基准地址
BASE_URL = 'http://192.168.10.131:8888/api/private/v1'

# excel格式测试用例文件配置
EXCEL_FILE_PATH = './data/test_data_all.xlsx'
SHEET_NAME = 'Sheet1'

# 数据库配置信息
DB_HOST = '192.168.10.131'
DB_PORT = 3306
DB_USER = 'root'
DB_PASSWORD = '123456'
DB_DATABASE = 'mydb'
DB_CHARSET = 'utf8'

# mysql销毁资源
SQL1 = "delete from sp_attribute where attr_name = '大小多少';"
SQL2 = "delete from sp_category where cat_name = '美的冰箱';"
SQL3 = "delete from sp_goods where goods_name = '空调1';"
