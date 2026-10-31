# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 14:52
# @Author  : XW
# @File    : excel_utils.py

import openpyxl


def read_excel(fileName, sheetName):
    workbook = openpyxl.load_workbook(fileName)
    # 打开excel文件
    # workbook = openpyxl.load_workbook('test_data.xlsx')

    # 选择表
    worksheet = workbook[sheetName]

    # 读取
    # print(dict(zip([1, 2, 3, 4], ['a', 'b', 'c', 'd'])))
    data = []  # 空列表，初始化数据
    # worksheet[第几行]，这里是拿第二行数据，生成一个key的列表
    keys = [cell.value for cell in worksheet[2]]
    # print(keys)
    # 从第三行开始拿，只返回值的信息
    # dict(zip(key, value))可以把读取到的数据转化成字典类型
    for row in worksheet.iter_rows(min_row=3, values_only=True):
        dict_data = dict(zip(keys, row))
        data.append(dict_data)

    # 关闭excel
    workbook.close()
    # 返回结果
    return data
