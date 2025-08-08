import requests, logging
from commons.var_extract import extract_value
from utils.db_utils import UseDataUtils
from config.setting import ASSERT_TYPES

logger = logging.getLogger(__name__)


def api_validate(resp: requests.Response, validate_value: dict) -> None:
    """
    断言类型拆分
    :param resp: 响应对象
    :param validate_value: 断言参数
    :return:
    """
    if not validate_value:
        logger.warning("未配置断言")
        return None
    try:
        for assert_type, assert_value in validate_value.items():
            logger.info(f"=======正在进行【{assert_type}】断言=======")
            if assert_type in ASSERT_TYPES.keys():
                # 判断是否是多层断言
                if all(isinstance(item, list) and len(item) == 4 for item in assert_value):
                    for assert_data in assert_value:
                        assert_handle(resp, assert_type, assert_data)
                else:
                    # 单层断言
                    assert_handle(resp, assert_type, assert_value)
            else:
                db_validate(assert_value)
    except Exception as e:
        logger.error(f"接口断言失败: {e}")
        raise e


def assert_handle(resp, assert_type, assert_value: list) -> bool:
    """
    常规断言
    :param resp: 接口响应对象
    :param assert_type: 断言类型
    :param assert_value: 断言参数 [期望值, 提取方式, 提取表达式, 索引]
    :return: bool 断言是否成功
    """
    # 参数验证
    if len(assert_value) != 4:
        logger.error(f"参数缺失，实际收到：{len(assert_value)}，参数：{assert_value}")
        return False

    expected, value_type, expr, index = assert_value
    index = 0 if index == "" else index

    # 提取实际值
    logger.info(f"提取变量：方式={value_type}，表达式={expr}，索引={index}")
    actual = extract_value(resp, value_type, expr, index)

    if actual is None:
        logger.error(f"提取结果为空，检查参数：方式={value_type}，表达式={expr}")
        return False

    # 执行断言
    assert_func = ASSERT_TYPES.get(assert_type)
    if not assert_func:
        logger.error(f"不支持的断言类型：{assert_type}")
        return False

    result = assert_func(expected, actual)

    # 记录断言结果
    if result:
        actual_display = len(actual) if assert_type == "length" else actual
        logger.info(f"断言成功：期望={expected}，实际={actual_display}")
    else:
        logger.error(f"实际结果为False，请检查提取方式={value_type}，提取公式={expr}")

    return result


def db_validate(assert_value):
    """
    数据库断言
    :param assert_value: 断言参数
    :return:
    """
    for assert_data in assert_value:
        if len(assert_data) != 4:
            logger.error(f"断言参数缺失，请检查参数：{assert_value}")
            return False

        conn_type, db_config_name, expect, sql_text = assert_data
        uu = UseDataUtils(conn_type, db_config_name)
        actual = uu.execute_query(sql_text)
        uu.close()


        if actual is None:
            logger.error(f"数据库查询结果为空，请检查SQL是否正确，SQL：{sql_text}")
            return False
        try:
            assert abs(float(expect) - actual) < 0.1
            logger.info(f"断言成功，预期结果={expect}，实际结果={actual}")
        except Exception as e:
            logger.error(f"断言失败，预期结果={expect}，实际结果={actual}，失败原因：{e}")
            raise