# 全局配置：环境地址、用例文件、数据库连接。改环境只改这里。
# ⚠️ 下面所有地址、端口、账号、密码都是示例值，请替换成你自己的环境。

# 环境基准地址（示例：本机 8888 端口）
BASE_URL = 'http://127.0.0.1:8888/api/private/v1'

# excel格式测试用例文件配置
EXCEL_FILE_PATH = './data/test_data_all.xlsx'
SHEET_NAME = 'Sheet1'

# 数据库配置信息（示例：本机 MySQL）
DB_HOST = '127.0.0.1'
DB_PORT = 3306
DB_USER = 'root'
DB_PASSWORD = '123456'
DB_DATABASE = 'mydb'
DB_CHARSET = 'utf8'

# mysql销毁资源：全部用例跑完后执行的清理语句（示例业务表，按自己的库改）
SQL1 = "delete from sp_attribute where attr_name = '大小多少';"
SQL2 = "delete from sp_category where cat_name = '美的冰箱';"
SQL3 = "delete from sp_goods where goods_name = '空调1';"
