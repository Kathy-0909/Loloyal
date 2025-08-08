import json
import logging
import re
from typing import Dict, Any
from utils.hot_loads import DebugTalk

logger = logging.getLogger(__name__)

# 预编译正则表达式
TEMPLATE_PATTERN = re.compile(r"\$\{(.*?)\((.*?)\)\}")


def replace_template(caseinfo: Dict[str, Any]) -> Dict[str, Any]:
    """
    扫描用例数据，处理需要进行变更更换的用例
    :param caseinfo: 用例数据
    :return: 完成处理的用例数据
    """
    str_caseinfo = json.dumps(caseinfo, ensure_ascii=False)
    # 没有模板表达式需要替换时，返回原始的caseinfo
    if "${" in str_caseinfo and "}" in str_caseinfo:
        matches = TEMPLATE_PATTERN.findall(str_caseinfo)
        debug_talk = DebugTalk()
        if not matches:
            return caseinfo
        for func_name, func_args in matches:
            method = getattr(debug_talk, func_name)
            old_vaue = "${" + func_name + "(" + func_args + ")}"
            if not hasattr(debug_talk, func_name):
                logger.warning(f"{func_name}方法不存在，请检查方法名称")
                continue
            if func_args == "":  # 没有参数处理
                new_value = method()
            else:
                if "," in func_args:  # 多个参数
                    new_value = method(*func_args.split(","))
                else:  # 单个参数
                    new_value = method(func_args)
            logger.info(f"{old_vaue}需要进行模板替换，替换为：{new_value}")
            logger.info(f"new_value 类型: {type(new_value)}, 值: {new_value}")
            str_caseinfo = str_caseinfo.replace(old_vaue, str(new_value))  #硬性需要格式为str,所以就可以在这里强制转换成str，不用写if判断
        new_caseinfo = json.loads(str_caseinfo)
        return new_caseinfo
    return caseinfo
