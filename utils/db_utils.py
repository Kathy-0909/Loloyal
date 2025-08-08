from decimal import Decimal
import logging
from utils.db_connect import Databases
from utils.get_configs import CU

logger = logging.getLogger(__name__)
databases_config = CU.get_config("Database_Config")


class UseDataUtils:
    """数据处理工具类"""

    def __init__(
            self, conn_type: str = "general", db_config_name: str = "Mid_Database"
    ):
        self.conn_type = conn_type
        self.db_config_name = db_config_name
        self.project_db_config = None
        self.conn = None
        self.cursor = None

    def get_conn_type(self):
        """拆分数据库连接类型"""
        # 获取对应项目下的数据库配置信息
        self.project_db_config = databases_config[self.db_config_name]
        try:
            dd = Databases(max_retries=databases_config["max_retries"])
            if self.conn_type.lower() == "ssh":
                logger.info("使用SSH隧道进行数据库连接")
                # 获取SSH连接所需的参数
                ssh_params = {
                    "ssh_host": self.project_db_config.get("ssh_host"),
                    "ssh_port": self.project_db_config.get("ssh_port"),
                    "ssh_user": self.project_db_config.get("ssh_user"),
                    "ssh_pwd": self.project_db_config.get("ssh_pwd"),
                    "db_host": self.project_db_config.get("db_host"),
                    "db_port": self.project_db_config.get("db_port"),
                    "db_user": self.project_db_config.get("db_user"),
                    "db_pwd": self.project_db_config.get("db_pwd"),
                    "db_name": self.project_db_config.get("db_name"),
                }
                return dd.ssh_connect_mysql(**ssh_params)
            elif self.conn_type.lower() == "general":
                logger.info("使用常规数据库连接")
                # 获取常规连接所需的参数
                general_params = {
                    "db_host": self.project_db_config.get("host"),
                    "db_port": self.project_db_config.get("port"),
                    "db_user": self.project_db_config.get("user"),
                    "db_pwd": self.project_db_config.get("pwd"),
                    "db_name": self.project_db_config.get("database"),
                }
                return dd.general_connection(**general_params)
            else:
                logger.error(f"错误的连接类型：{self.conn_type}")
        except Exception as e:
            logger.error(f"数据库连接创建失败: {e}")
            raise e

    def execute_query(self, sql):
        """执行查询语句"""
        try:
            self.conn, self.cursor = self.get_conn_type()
            self.cursor.execute(sql)
            result = self.cursor.fetchone()[0]
            logger.info(f"SQL查询结果: {result}")
            if isinstance(result, Decimal):
                return float(result)
            elif result is None:
                return None
            return result
        except Exception as e:
            logger.error(f"查询执行失败: {e}")
            return None

    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
        logger.info("数据库连接已关闭")