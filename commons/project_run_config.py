import logging
from utils.get_configs import CU

logger = logging.getLogger(__name__)
project_config = CU.get_config("Test_Project")


def get_project_config():
    """
    获取项目运行配置，判断哪些项目需要执行测试
    :return: 需要执行测试的项目列表和不需要执行测试的项目列表
    """
    # 存储需要执行测试的项目
    need_test_projects = []
    # 存储不需要执行测试的项目
    skip_test_projects = []

    # 判断哪些项目需要执行测试
    for project_name, project_value in project_config.items():
        # 单项目执行
        if project_name == "single_file" and project_value:
            need_test_projects.append(project_name)
        # 多项目执行
        else:
            if project_value:
                need_test_projects.append(project_name)
            else:
                skip_test_projects.append(project_name)
    return need_test_projects, skip_test_projects
