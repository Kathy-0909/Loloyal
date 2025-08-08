import logging
import requests
from utils.generate_report import add_allure_step
import time
logger = logging.getLogger(__name__)


class AllRequests:

    def __init__(self):
        self._sess = requests.Session()

    def _files_load(self, files_dict: dict) -> dict:
        """
        处理文件上传参数
        :param files_dict: 文件上传参数
        :return: 处理后的文件上传参数
        """
        files = {}
        try:
            for file_name, file_path in files_dict.items():
                files[file_name] = open(file_path, "rb")
            return files
        except Exception as e:
            logger.error(f"文件上传参数，处理失败: {e}")
            raise e

    def send_request(self, **kwargs: dict) -> requests.Response:
        """
        接口统一请求
        :param kwargs: 符合接口请求四要素的参数
        :return: 接口响应对象
        """
        time.sleep(3)
        try:
            if "files" in kwargs.keys():
                kwargs["files"] = self._files_load(kwargs["files"])
            for key in kwargs.keys():
                add_allure_step(f"请求{key}参数: {kwargs[key]}")
            resp = self._sess.request(**kwargs)
            response_time = resp.elapsed.total_seconds() * 1000
            # 安全地处理响应结果
            content_type = resp.headers.get("Content-Type", "")
            if "json" in content_type.lower():
                try:
                    # 检查响应内容是否为空
                    if resp.text.strip():
                        result = resp.json()
                    else:
                        result = {}  # 空响应返回空字典
                except ValueError as e:
                    # JSON 解析失败时返回原始文本
                    logger.warning(f"JSON解析失败，返回原始文本: {e}")
                    result = resp.text
            else:
                result = resp.text
            add_allure_step(f"响应时间：{response_time:.2f}ms")
            add_allure_step(f"响应结果：{result}")
            add_allure_step(f"响应状态码：{resp.status_code}")
            return resp
        except Exception as e:
            logger.error(f"接口请求失败: {e}")
            raise e


request_client = AllRequests()
