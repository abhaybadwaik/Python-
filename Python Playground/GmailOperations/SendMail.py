import smtplib
# creates SMTP session
s = smtplib.SMTP('smtp.gmail.com', 587)
# start TLS for security
s.starttls()
# Authentication
s.login("abhaybadwaik.eidiko@gmail.com", "cxfr lssm ayxq drjk")
# message to be sent
message = "Hi this is my first code of smtp"
# sending the mail
s.sendmail("abhaybadwaik.eidiko@gmail.com", "abhaybadwaik.eidiko@gmail.com", message)
# terminating the session
s.quit()



#BY ADDING SUBJECT
# import smtplib
# from email.mime.text import MIMEText
#
# # Create SMTP session
# s = smtplib.SMTP('smtp.gmail.com', 587)
#
# # Start TLS for security
# s.starttls()
#
# # Authentication
# s.login("abhaybadwaik.eidiko@gmail.com", "cxfr lssm ayxq drjk")
#
# # Create a MIMEText object with the email message
# message = MIMEText("Hi, this is my first code using smtp")
# message['From'] = "abhaybadwaik.eidiko@gmail.com"
# message['To'] = "abhaybadwaik.eidiko@gmail.com"
# message['Subject'] = "Hello from smtplib"
#
# # Sending the mail
# s.sendmail(message['From'], message['To'], message.as_string())
#
# # Terminating the session
# s.quit()
