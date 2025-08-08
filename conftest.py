import datetime
import logging
import time
import pytest
from utils.clear_files import DC
from utils.generate_report import report_allure
from utils.get_configs import CU
from utils.dingtalk_utils import DingTalkRobotNotice
from utils.send_email_utils import SendEmail

logger = logging.getLogger(__name__)
smtp_config = CU.get_config("SMTP", "switch")
ddtk_config = CU.get_config("DingTalk_RobotNotice", "switch")
allure_config = CU.get_config(config_key="Test_Report_Generate")


@pytest.fixture(scope="session", autouse=True)
def api_fixture():
    """测试前后置处理"""
    DC.data_clear()  # 清除历史数据
    yield


def pytest_configure(config):
    """设置日志文件名称，通过时间戳生成保存每次执行测试的日志文件"""
    new_log_file = (
        f'./outputs/log/api-{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}.log'
    )
    config.option.log_file = new_log_file


def pytest_terminal_summary(terminalreporter):
    """收集测试结果数据"""
    passed = len(terminalreporter.stats.get("passed", []))
    failed = len(terminalreporter.stats.get("failed", []))
    skipped = len(terminalreporter.stats.get("skipped", []))
    error = len(terminalreporter.stats.get("error", []))
    total = passed + failed + skipped + error
    duration = round(time.time() - terminalreporter._sessionstarttime, 2)
    logger.info(
        f"执行用例数：{total}，通过：{passed}，失败：{failed}，跳过：{skipped}，错误：{error}，耗时：{duration}秒"
    )
    data = {
        "total": total,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "error": error,
        "duration": duration,
    }

    if isinstance(allure_config, bool) and allure_config:
        report_allure()
    else:
        logger.warning("未开启生成测试报告功能开关")

    if isinstance(smtp_config, bool) and smtp_config:
        SendEmail().send_email(data)
    else:
        logger.warning("未开启发送邮件功能开关")

    if isinstance(ddtk_config, bool) and ddtk_config:
        DingTalkRobotNotice().send_dingtalk_msg(data)
    else:
        logger.warning("未开启钉钉通知功能开关")
