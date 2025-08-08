import glob
import logging
from typing import List
from commons.project_run_config import get_project_config
from utils.get_configs import CU
from utils.get_project_name import get_project_name

logger = logging.getLogger(__name__)
project_name_list = get_project_name()


def get_case_path() -> List[str]:
    """
    根据项目配置文件获取需要执行测试的用例路径
    :return: 用例路径列表
    """
    try:
        need_test_projects, skip_test_projects = get_project_config()
        logger.info("=== 项目测试配置 ===")
        logger.info(f"需要执行测试的项目: {need_test_projects}")
        logger.info(f"跳过测试的项目: {skip_test_projects}")
        if not need_test_projects:
            logger.warning("没有配置需要测试的项目")
            return []
        # 如果需要测试的项目包含所有支持的项目，返回所有测试用例
        if len(need_test_projects) >= len(project_name_list):
            return glob.glob("datas/**/*.yaml", recursive=True)
        return _get_specific_test_cases(need_test_projects, project_name_list)
    except Exception as e:
        logger.error(f"获取测试用例路径失败，错误信息为：{e}")
        return []


def _get_specific_test_cases(
        need_test_projects: List, supported_projects: List
) -> List[str]:
    """
    获取指定项目的测试用例
    :param need_test_projects: 需要测试的项目列表
    :param supported_projects: 支持的项目列表
    :return: 测试用例路径列表
    """
    case_paths = []
    for project_name in need_test_projects:
        if project_name in supported_projects and project_name != 'single_file':
            # 获取指定项目下的所有测试用例
            project_cases = glob.glob(f"datas/{project_name}/**/*.yaml", recursive=True)
        else:
            # 自定义文件或文件列表
            project_cases = _get_custom_cases(project_name)
        case_paths.extend(project_cases)
    return case_paths


def _get_custom_cases(case_specification: str) -> List[str]:
    """
    获取自定义测试用例
    :param case_specification: 用例规范，可以是单文件名或逗号分隔的多文件名
    :return: 测试用例路径列表
    """
    case_paths = []
    case_name = CU.get_config("Test_Project", case_specification)
    # 处理逗号分隔的多个文件
    case_names = [name for name in case_name.split(",")]
    for case_name in case_names:
        if case_name:  # 确保不为空
            file_cases = glob.glob(f"datas/**/{case_name}.yaml", recursive=True)
            case_paths.extend(file_cases)

    return case_paths
