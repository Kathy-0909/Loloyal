import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class Model:
    """数据模版"""

    model: str
    title: str
    request: dict

    skip: bool = None
    extract: dict = None
    validate: dict = None


def verify_model(caseinfo):
    """验证数据模版"""
    try:
        Model(**caseinfo)
        return caseinfo
    except Exception as e:
        logger.error(f"数据模版验证失败：{e}")
        raise e
