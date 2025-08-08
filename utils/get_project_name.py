from utils.get_configs import CU

project_config: dict = CU.get_config('Test_Project')


def get_project_name():
    """
    动态获取项目名称
    :return:
    """
    project_name_list = []
    for project_name in project_config.keys():
        project_name_list.append(project_name)
    return CU.get_config('Test_Project')
