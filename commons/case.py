import logging
import pytest
from commons.all_request import request_client
from commons.assert_result import api_validate
from commons.model import verify_model
from commons.template_replace import replace_template
from commons.var_extract import save_var


logger = logging.getLogger(__name__)


def execute_case(caseinfo: dict) -> None:
    """
    执行用例
    :param caseinfo: 用例数据
    :return:
    """
    logger.info(f"执行用例：{caseinfo.get('model')}==>{caseinfo.get('title')}")
    try:
        if not caseinfo.get("skip"):
            new_caseinfo = replace_template(verify_model(caseinfo))
            resp = request_client.send_request(**new_caseinfo["request"])
            # 提取变量
            save_var(resp, new_caseinfo.get("extract"))
            # 接口断言
            api_validate(resp, new_caseinfo.get("validate"))
        else:
            logger.warning("此用例跳过执行。")
            pytest.skip()
    except Exception as e:
        logger.error(f"用例执行失败，错误信息为：{e}")
        raise e
