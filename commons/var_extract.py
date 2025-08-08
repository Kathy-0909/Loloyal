import copy
import logging
from config.setting import EXTRACT_TYPES
from utils.file_handle import write_extract

logger = logging.getLogger(__name__)


def _save_extracted_values(key: str, result) -> None:
    """保存提取的值，处理单值和多值情况"""
    if isinstance(result, list):
        for i, item in enumerate(result):
            write_extract({f"{key}_{i}": item})
    else:
        write_extract({key: result})


def extract_value(resp, save_type: str, expr: str, index) -> any:
    """从响应中提取值"""
    # 准备响应对象
    prepared_resp = copy.deepcopy(resp)

    # 仅当需要访问响应体时才检查空值
    if save_type in EXTRACT_TYPES.keys() and prepared_resp is None:
        logger.error(f"提取变量失败，响应对象为空（提取类型：{save_type}）")
        return None

    try:
        # 仅当需要处理JSON时才转换（避免影响状态码等属性的获取）
        if save_type in EXTRACT_TYPES.keys() and prepared_resp is not None:
            prepared_resp.json = prepared_resp.json()  # 将方法设置为属性

        logger.info(f'接口响应类型：{type(prepared_resp)}')

        if save_type in EXTRACT_TYPES.keys() and prepared_resp is not None:
            index = index if index != "" else 0
            func = EXTRACT_TYPES.get(save_type)
            return func(prepared_resp, expr, index)

        # 直接返回响应属性值（如status_code等）
        return getattr(prepared_resp, save_type) if prepared_resp is not None else None
    except Exception as e:
        logger.error(f"提取变量失败，请检查表达式 {expr} 是否正确，错误信息：{e}")
        return None


def save_var(resp, data):
    """
    保存接口关联中间变量
    :param resp: 接口响应对象
    :param data: 提取参数
    :return:
    """
    if not data:
        logger.warning("接口关联未设置变量提取")
        return None
    for key, value in data.items():
        try:
            save_type, expr, index = value
            logger.info(f"接口关联变量提取：提取方式={save_type}，提取公式={expr}")
            # 提取值
            result = extract_value(resp, save_type, expr, index)
            # 保存值
            _save_extracted_values(key, result)
            logger.info(f"提取变量成功，变量名：{key}，变量值：{result}")
        except Exception as e:
            logger.error(f"提取变量 {key} 失败：{e}")
            return None
