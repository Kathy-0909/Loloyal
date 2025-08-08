import re
import jsonpath

# 断言类型
ASSERT_TYPES: dict = {
    # 断言类型          预期结果，实际结果
    "contains": lambda expect, actual: expect in actual,  # 包含断言
    "equal": lambda expect, actual: expect == actual,  # 相等断言
    "not_equal": lambda expect, actual: expect != actual,  # 不相等断言
    "not_contains": lambda expect, actual: expect not in actual,  # 不包含断言
    "type": lambda expect, actual: type(expect) == type(actual),  # 数据类型断言
    "length": lambda expect, actual: int(expect) == len(actual),  # 长度断言
    'find_in_list': lambda data, expr, index: next((item['status'] for item in data['templates'] if item['id'] == int(expr)),None)
}

# 数据提取方式
EXTRACT_TYPES: dict = {
    # 数据提取方式   接口响应，提取表达式，下标
    "json": lambda resp, expr, index: jsonpath.jsonpath(resp.json, expr)[index],  # 单个结果提取-json
    "text": lambda resp, expr, index: re.findall(expr, resp.text)[index],  # 单个结果提取-正则/文本提取
    "json_all": lambda resp, expr, index: jsonpath.jsonpath(resp.json, expr),  # 批量结果提取-json
    "text_all": lambda resp, expr, index: re.findall(expr, resp.text),  # 批量结果提取-正则/文本提取
}

