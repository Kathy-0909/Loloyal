import logging
import os.path
import shutil
import os.path
from glob import glob

logger = logging.getLogger(__name__)


class DataClearUtils:
    """数据清理工具类"""

    def _clear_extract(self):
        """清除extract文件数据"""
        with open("extract.yaml", "w") as f:
            f.truncate()

    def _clear_logs(self):
        """清理历史日志文件，保留最新的3个"""
        log_files = glob(os.path.join('./outputs/log', '*.log'))
        if len(log_files) > 3:
            # 按修改时间排序，最新的在前
            log_files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            # 保留最新的3个，删除其余的
            files_to_delete = log_files[3:]
            for file_path in files_to_delete:
                try:
                    os.remove(file_path)
                except Exception as e:
                    logger.error(f"删除日志文件失败 {file_path}: {e}")

    def _clear_reports(self):
        """清理测试报告数据，保留最新的3个"""
        report_files = glob(os.path.join('./outputs/reports', '*'))
        dirs = [d for d in report_files if os.path.isdir(d)]
        if len(dirs) > 3:
            # 按修改时间排序，最新的在前
            dirs.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            # 保留最新的3个，删除其余的
            dirs_to_delete = dirs[3:]
            for dir_path in dirs_to_delete:
                try:
                    shutil.rmtree(dir_path)
                except Exception as e:
                    logger.error(f"删除报告目录失败 {dir_path}: {e}")

    def data_clear(self):
        """数据清理"""
        self._clear_extract()
        self._clear_logs()
        self._clear_reports()


DC = DataClearUtils()
