import smtplib

list = ['abhaybadwaik.eidiko@gmail.com',
    "samikshagulrandheeidiko@gmail.com",
    'monaliraut.eidiko@gmail.com']

for i in list:
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login("abhaybadwaik.eidiko@gmail.com", "cxfr lssm ayxq drjk")
    message = "Shortest Code To Send To Multiple People"
    s.sendmail("abhaybadwaik.eidiko@gmail.com", i, message)
    s.quit()
