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
message['Subject'] = 'I am sending this email using smtplib! Did you receive it? If so, please respond to this message.'

body = 'Welcome to Python'
message.attach(MIMEText(body, 'plain'))


filepaths = [
    '/home/bandaru/Desktop/DatabaseOp/Yahoo.txt',
    '/home/bandaru/Desktop/DatabaseOp/fein.pdf'
]

for filepath in filepaths:
    attachment = open(filepath, 'rb')
    part = MIMEBase('application', 'octet-stream')
    part.set_payload(attachment.read())
    encoders.encode_base64(part)
    part.add_header('Content-Disposition', f'attachment; filename= {filepath}')
    message.attach(part)

gmails = [
    'abhaybadwaik.eidiko@gmail.com',
    "samikshagulrandheeidiko@gmail.com",
    'monaliraut.eidiko@gmail.com'
]

s.sendmail(user, gmails, message.as_string())
s.quit()
