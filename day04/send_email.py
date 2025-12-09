# 发送邮件
import smtplib
from send_email.header import Header
from send_email.message import EmailMessage
from send_email.mime.multipart import MIMEMultipart
from send_email.mime.text import MIMEText

from day04.serialization import api_key

# QQ邮箱授权码（非登录密码）
email_key = "zsyuqjmxxtezhaga"
# 发件人邮箱地址
from_email = "1933848966@qq.com"
# 收件人邮箱地址
to_email = "liuyia2022@163.com"


# 创建一个多部分邮件对象
email = MIMEMultipart()

# 设置发件人
email["from"] = from_email
# 设置收件人
email["to"] = to_email
# 设置邮件主题，使用UTF-8编码
email["subject"] = Header("测试邮件", "utf-8")

# 邮件正文内容
content = "这是一个py测试发送邮件"

# 将正文内容添加到邮件中，设置为纯文本格式，使用UTF-8编码
email.attach(MIMEText(content, "plain", "utf-8"))

# 连接QQ邮件服务器，使用SSL加密，端口465
smtp_obj = smtplib.SMTP_SSL("smtp.qq.com", 465)

# 登录邮箱，使用邮箱地址和授权码
smtp_obj.login(from_email, email_key)

# 发送邮件
smtp_obj.sendmail(from_email, to_email, email.as_string())





