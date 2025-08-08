import logging
import smtplib
from email.mime.text import MIMEText
from email.header import Header
from email.utils import formataddr
from utils.get_configs import CU

logger = logging.getLogger(__name__)
mail_config = CU.get_config("SMTP")
title = CU.get_config("Base_Test_Config", "Test_Report_Title")


class SendEmail:
    """邮件推送"""

    def __init__(self):
        # 初始化邮箱服务器配置
        self.switch = mail_config.get("switch")
        self.smtp_server = mail_config.get("smtp_server")
        self.smtp_port = mail_config.get("smtp_port")
        self.sender_email = mail_config.get("sender_email")
        self.sender_password = mail_config.get("sender_password")
        self.recipient_email = mail_config.get("recipient_email")
        self.sender = mail_config.get("sender")
        self.recipient = mail_config.get("recipient")

    def _email_body(self, data):
        """
        邮件模版数据替换
        :param data: 测试数据
        :return: 完成数据替换，可以进行发送的邮件
        """
        total = data.get("total")
        passed = data.get("passed")
        failed = data.get("failed")
        error = data.get("error")
        skipped = data.get("skipped")

        # 读取HTML模板文件
        template_path = "config/email_template.html"
        with open(template_path, "r", encoding="utf-8") as f:
            template_content = f.read()

        # 构建替换数据字典
        replacement_data = {
            "total": total,
            "passed": passed,
            "failed": failed,
            "error": error,
            "skipped": skipped,
            "success_rate": f"{round(((passed + skipped) / total) * 100, 2)}%",
            "passed_percent": f"{round((passed / total) * 100, 2)}%",
            "failed_percent": f"{round((failed / total) * 100, 2)}%",
            "error_percent": f"{round((error / total) * 100, 2)}%",
            "skipped_percent": f"{round((skipped / total) * 100, 2)}%",
        }
        # 替换占位符
        email_body = template_content
        for key, value in replacement_data.items():
            email_body = email_body.replace("{{ " + key + " }}", str(value))
        return email_body

    def send_email(self, result_data: dict):
        """
        邮件推送
        :param result_data: 测试数据
        :return:
        """
        logger.info("开始发送邮件...")
        # 构建邮件内容
        msg = MIMEText(self._email_body(result_data), "html", "utf-8")
        msg["From"] = formataddr((self.sender, self.sender_email))
        # 处理收件人名称
        if len(self.recipient) == len(self.recipient_email):
            # 如果收件人名称也是列表且长度匹配
            to_addresses = [
                formataddr((name, email))
                for name, email in zip(self.recipient, self.recipient_email)
            ]
            msg["To"] = ", ".join(to_addresses)
        else:
            # 如果收件人名称不是列表或长度不匹配
            logger.warning("收件人名称列表长度与收件人邮箱列表长度不匹配，请检查。")
        msg["Subject"] = Header(title, "utf-8")
        # 连接邮件服务器并发送
        server = smtplib.SMTP_SSL(self.smtp_server, self.smtp_port)
        try:
            server.login(self.sender_email, self.sender_password)
            response = server.sendmail(
                self.sender_email, self.recipient_email, msg.as_string()
            )
            if not response:
                logger.info(f"邮件发送成功！收件人: {', '.join(self.recipient_email)}")
            else:
                logger.warning(f"邮件可能已发送，但服务器返回非预期响应: {response}")
        except Exception as e:
            logger.error(f"邮件发送失败，错误原因: {e}")
        finally:
            server.quit()
