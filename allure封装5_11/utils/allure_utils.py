# -*- coding: utf-8 -*-
# @Time    : 2026/10/31 10:56
# @Author  : XW
# @File    : allure_utils.py
import allure


def allure_init(case):
    # 初始化allure报告，动态设置模块名称
    allure.dynamic.feature(case['feature'])
    allure.dynamic.story(case['story'])
    # 优化显示格式
    allure.dynamic.title(f"ID:{case['id']} -- Title:{case['title']}")



