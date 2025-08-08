import logging
import yaml
from typing import Any

logger = logging.getLogger(__name__)


class ConfigUtils:
    """配置工具类"""

    def _get_config_file_data(self):
        """
        获取配置文件数据
        :return: 返回配置文件数据
        """
        with open("config/config.yaml", "r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    def get_config(self, config_node: str = "Base_Test_Config", config_key=None) -> Any:
        """
        获取配置数据
        :param config_node: 配置节点
        :param config_key: 配置Key
        :return: 返回配置数据
        """
        try:
            if config_key:
                return self._get_config_file_data()[config_node][config_key]
            return self._get_config_file_data()[config_node]
        except Exception as e:
            logger.warning(f"配置{config_key}不存在：{e}")
            return None


# 实例化配置工具类
CU = ConfigUtils()
