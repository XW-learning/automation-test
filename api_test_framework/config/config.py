# 全局配置：环境地址、用例文件、数据库连接。
# ⚠️ 这里是「示例值」，真实环境请写在同目录的 local_config.py 里（该文件不进仓库，见 .gitignore）。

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


# ------------------------------------------------------------------
# 本地私有配置覆盖：存在 config/local_config.py 时，用它里面的同名变量
# 覆盖上面的示例值。这个文件已被 .gitignore 屏蔽，不会上传。
# 没有这个文件时保持示例值，框架照样能启动。
# ------------------------------------------------------------------
try:
    from .local_config import *  # noqa: F401,F403
except ImportError:
    pass
