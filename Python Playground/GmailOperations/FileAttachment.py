import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

user = 'abhaybadwaik.eidiko@gmail.com'
password = 'cxfr lssm ayxq drjk'

s = smtplib.SMTP('smtp.gmail.com', 587)
s.starttls()
s.login(user, password)

message = MIMEMultipart()
message['From'] = user
# message['To'] = 'abhaybadwaik.eidiko@gmail.com'
message['Subject'] = 'I am sending this email using smtplib! To Check file get attached or Not.'

body = 'Welcome to Python'
message.attach(MIMEText(body, 'plain'))

filename = ['/home/bandaru/Desktop/DatabaseOp/Yahoo.txt'
            ]
attachment = open(filename, 'rb')

part = MIMEBase('application', 'octet-stream')
part.set_payload(attachment.read())
encoders.encode_base64(part)
part.add_header('Content-Disposition', f'attachment; filename= {filename}')

message.attach(part)

gmails = [
    'abhaybadwaik.eidiko@gmail.com'
]

s.sendmail(user, gmails, message.as_string())

s.quit()
