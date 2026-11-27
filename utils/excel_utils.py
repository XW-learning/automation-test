# -*- coding: utf-8 -*-
# @Time    : 2026/10/26 14:52
# @Author  : XW
# @File    : excel_utils.py
import openpyxl


def read_excel(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    # 选择表
    worksheet = workbook[sheet_name]
    data = []  # 空列表，初始化数据
    # 第 1 行是字段的中文说明，第 2 行才是真正的 key，所以取 worksheet[2]
    keys = [cell.value for cell in worksheet[2]]
    # 从第三行开始拿，只返回值的信息
    # dict(zip(key, value)) 可以把读取到的数据转化成字典类型
    for row in worksheet.iter_rows(min_row=3, values_only=True):
        dict_data = dict(zip(keys, row))
        # 如果读取到的 is_true 字段为 TRUE，则 append，否则不 append
        if dict_data['is_true']:
            data.append(dict_data)

    # 关闭excel
    workbook.close()
    # 返回结果
    return data
