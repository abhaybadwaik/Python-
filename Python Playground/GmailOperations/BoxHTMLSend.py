import smtplib
from email.message import EmailMessage

user = 'abhaybadwaik.eidiko@gmail.com'
password = 'cxfr lssm ayxq drjk'


msg = EmailMessage()
msg['Subject'] = 'HTML table'
msg['From'] = user
msg['To'] = 'abhaybadwaik.eidiko@gmail.com'
msg.set_content('''
<!DOCTYPE html>
<html>
<body>
    <table>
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

''', subtype='html')

with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
    smtp.login(user, password)
    smtp.send_message(msg)

