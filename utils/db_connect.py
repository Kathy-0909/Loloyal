import logging
import os
import time
import pymysql
from sshtunnel import SSHTunnelForwarder

logger = logging.getLogger(__name__)


class Databases:
    """数据库连接"""

    def __init__(self, max_retries: int = None):
        self.max_retries = max_retries

    def _sshtunnel_connect(
            self, ssh_host, ssh_port, ssh_user, ssh_pwd, db_host, db_port
    ):
        """创建SSH连接"""
        for attempt in range(self.max_retries + 1):
            try:
                # 使用私钥文件
                if ssh_pwd and os.path.exists(ssh_pwd):
                    logger.info(f"使用私钥文件进行SSH认证: {ssh_pwd}")
                    tunnel = SSHTunnelForwarder(
                        (ssh_host, ssh_port),
                        ssh_username=ssh_user,
                        ssh_pkey=ssh_pwd,
                        remote_bind_address=(db_host, db_port),
                    )
                # 使用密码
                else:
                    tunnel = SSHTunnelForwarder(
                        (ssh_host, ssh_port),
                        ssh_username=ssh_user,
                        ssh_password=ssh_pwd,
                        remote_bind_address=(db_host, db_port),
                    )
                tunnel.start()
                logger.info(f"SSH隧道连接成功，尝试次数：{attempt + 1}")
                return tunnel
            except Exception as e:
                logger.warning(f"SSH隧道连接尝试 {attempt + 1} 失败，失败原因：{e}")
                if attempt < self.max_retries:
                    logger.info("等待3秒后重试...")
                    time.sleep(3)
                else:
                    logger.error("达到最大重试次数，放弃连接。")
                    raise e

    def ssh_connect_mysql(
            self, ssh_host, ssh_port, ssh_user, ssh_pwd, db_host, db_port, db_user, db_pwd, db_name
    ):
        """数据库SSH连接"""
        try:
            local_bind_port = self._sshtunnel_connect(
                ssh_host, ssh_port, ssh_user, ssh_pwd, db_host, db_port
            ).local_bind_port
            conn = pymysql.connect(
                host='127.0.0.1',  # SSH隧道连接应该使用localhost
                port=local_bind_port,
                user=db_user,  # 使用数据库用户名，不是SSH用户名
                password=db_pwd,
                database=db_name,
            )
            cursor = conn.cursor()
            logger.info("数据库连接成功")
            return conn, cursor
        except Exception as e:
            logger.error(f"数据库连接失败，失败原因：{e}")
            raise e

    def general_connection(self, db_host, db_port, db_user, db_pwd, db_name):
        """常规数据库连接"""
        try:
            conn = pymysql.connect(
                host=db_host,
                port=int(db_port),
                user=db_user,
                password=db_pwd,
                database=db_name,
            )
            cursor = conn.cursor()
            logger.info("数据库连接成功")
            return conn, cursor
        except Exception as e:
            logger.error(f"数据库连接失败，失败原因：{e}")
            raise e