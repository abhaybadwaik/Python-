import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
user = 'abhaybadwaik.eidiko@gmail.com'
password = 'cxfr lssm ayxq drjk'

s = smtplib.SMTP('smtp.gmail.com', 587)
s.starttls()
s.login(user,password )

msg = MIMEMultipart()
msg['From'] = user
msg['To'] = ''
msg['Subject'] = 'HTML table'
# body of the email
body = '''
<!DOCTYPE html>
<html>
<head>
    <style>
        table,
        th,
        td {
            border: 1px solid black;
        }
    </style>
</head>
<body>
    <table style="width:100%">
        <tr>
            <th>Firstname</th>
            <th>Lastname</th>
            <th>Age</th>
        </tr>
        <tr>
            <td>Priya</td>
            <td>Sharma</td>
            <td>24</td>
        </tr>
        <tr>
            <td>Arun</td>
            <td>Singh</td>
            <td>32</td>
        </tr>
        <tr>
            <td>Sam</td>
            <td>Watson</td>
            <td>41</td>
        </tr>
    </table>
</body>
</html>
'''
msg.attach(MIMEText(body,'html'))
s.sendmail(user, "abhaybadwaik.eidiko@gmail.com", msg.as_string())
s.quit()