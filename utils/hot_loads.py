import datetime
import logging
import yaml
import base64
from typing import Any
from utils.fake_user_generator import UserGenerator
from utils.get_configs import CU

logger = logging.getLogger(__name__)
base_config = CU.get_config()


class DebugTalk:
    """热加载工具类"""

    def env(self, key: str) -> Any:
        """
        获取项目环境地址
        :param key: 环境地址类型
        :return: 环境地址
        """
        try:
            return base_config.get(key)
        except Exception as e:
            logger.error(f"获取项目环境地址时发生错误: {e}")
            return None

    def read_extract(self, var_name: str) -> Any:
        """
        读取Extract文件保存的变量值
        :param var_name: 变量名称
        :return: 变量值
        """
        try:
            with open("extract.yaml", "r", encoding="utf-8") as f:
                return yaml.safe_load(f)[var_name]
        except Exception as e:
            logger.error(f"Extract文件未读取到{var_name}需要的结果: {e}")
            return None

    def read_token(self, token_name):
        """
        获取鉴权码
        :param token_name: Token名称
        :return: 返回Token值
        """
        try:
            with open("extract.yaml", "r", encoding="utf-8") as f:
                token_data = yaml.safe_load(f)[token_name]
                return f'Bearer {token_data}'
        except Exception as e:
            logger.error(f"{token_name}未读取到Token值: {e}")
            return None

    def base64_encode(self, text: str):
        """
        base64加密
        :param text: 待加密的文本
        :return: base64编码后的字符串
        """
        try:
            if isinstance(text, str):
                text = text.encode("utf-8")
            return base64.b64encode(text).decode("utf-8")
        except Exception as e:
            logger.error(f"base64加密时发生错误: {e}")
            return None

    def base64_decode(self, text: str):
        """
        base64解密
        :param text: 待解密的文本
        :return: 解密后的字符串
        """
        try:
            if isinstance(text, str):
                text = text.encode("utf-8")
            return base64.b64decode(text).decode("utf-8")
        except Exception as e:
            logger.error(f"base64解密时发生错误: {e}")
            return None

    def user_info(self, key: str):
        """
        动态生成用户信息
        :param key: 用户信息类型
        :return: 用户信息
        """
        user_type = {
            "name": "generate_name",
            "phone": "generate_phone",
            "email": "generate_email",
            "project": "project_name",  # 项目名称 test_project+时间戳
        }
        try:
            return getattr(UserGenerator(), user_type.get(key))()
        except Exception as e:
            logger.error(f"生成用户信息时发生错误: {e}")
            return None

    def get_random_time(self):
        """
        获取随机时间
        :return: 随机时间
        """
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")



class TimeUtils:
    @staticmethod
    def get_current_date():
        """
        获取当前日期（格式：YYYY-MM-DD）
        适用于SQL查询中的日期条件
        :return: 当前日期字符串，如 '2025-02-22'
        """
        return datetime.datetime.now().strftime("%Y-%m-%d")

    @staticmethod
    def get_current_datetime():
        """
        获取当前完整时间（格式：YYYY-MM-DD HH:MM:SS）
        :return: 当前时间字符串，如 '2025-02-22 15:30:45'
        """
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def get_sql_condition_with_current_date(column_name):
        """
        生成SQL查询条件字符串（使用当前日期）
        :param column_name: 要比较的列名
        :return: SQL条件字符串，如 "date_column = '2025-02-22'"
        """
        current_date = TimeUtils.get_current_date()
        return f"{column_name} = '{current_date}'"