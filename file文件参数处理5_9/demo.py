# -*- coding: utf-8 -*-
# @Time    : 2026/10/30 11:38
# @Author  : XW
# @File    : demo.py
from pprint import pprint

import requests

login_data = {
    'method': 'post',
    'url': 'http://192.168.10.131:8888/api/private/v1/login',
    'data': {'username': 'admin', 'password': '123456'}
}

upload_file = {
    'method': 'post',
    'url': 'http://192.168.10.131:8888/api/private/v1/upload',
    'headers': None,
    'files': {'file': ('1.png', open('./file/1.png', 'rb'), 'image/png')}
}

# 登录
login_res = requests.request(**login_data)
token = login_res.json()['data']['token']
# print(token)

# 文件上传
upload_file['headers'] = {'Authorization': token}
# file对应的值为：{参数名: 元组}
# 参数名在接口文档中对应的是file，这个由文档决定
# 参数值元祖(参数1, 参数2, 参数3)
# 参数1: 上传服务器使用到的文件名，如果没传，默认使用参数2中的open()函数中打开的文件的文件名
# 参数2: 用open()函数打开的文件对象, open('文件地址', '打开模式')
# 参数3: 文件类型
# upload_file['files'] = {'file': (参数1, 参数2, 参数3)}
# upload_file['files'] = {'file': ('1.png', open('./file/1.png', 'rb'), 'image/png')}
# pprint(upload_file)
upload_res = requests.request(**upload_file)
pprint(upload_res.json())

