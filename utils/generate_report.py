import logging
import os
import time
import allure

logger = logging.getLogger(__name__)


def report_allure():
    """生成测试报告"""
    try:
        report_file = f'./outputs/reports/test-{time.strftime("%Y%m%d%H%M%S")}'
        os.makedirs(report_file)
        os.system("allure generate ./outputs/temps -o " + report_file)
        logger.info("测试报告生成成功")
    except Exception as e:
        logger.error(f"测试报告生成失败，失败原因：{e}")


def add_allure_step(text: str):
    """
    在Allure报告测试步骤中添加内容
    :param text: 需要添加的文本内容
    :return:
    """
    with allure.step(text):
        pass
    logger.info(text)
