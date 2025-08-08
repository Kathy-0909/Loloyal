import logging
import os
import allure
import pytest
from commons.case import execute_case
from commons.get_case import get_case_path
from utils.file_handle import read_yaml
from utils.get_configs import CU

logger = logging.getLogger(__name__)
title = CU.get_config(config_key="Test_Report_Title")


@allure.epic(title)
class TestAffiliateApi:
    pass

class TestLoloyalApi:
    pass


def create_func_case(path):
    """
    创建测试用例
    :param path: 用例YAML文件路径
    :return: 执行测试的方法
    """

    @pytest.mark.parametrize('caseinfo', read_yaml(path))
    def func(self, caseinfo):
        allure.dynamic.story(caseinfo['model'])
        allure.dynamic.title(caseinfo['title'])
        logger.info("=============================开始执行测试=============================")
        execute_case(caseinfo)
        logger.info("=============================测试执行完毕=============================\n")

    return func


# 动态构建符合Pytest命名规则的测试用例
for file_path in get_case_path():
    file_name = os.path.basename(file_path).replace('.yaml', '')
    setattr(TestLoloyalApi, f'test_{file_name}', create_func_case(file_path))
