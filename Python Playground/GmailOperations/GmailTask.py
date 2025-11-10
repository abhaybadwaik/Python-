import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import imaplib
import email
from email.header import decode_header
import os
import openpyxl
from openpyxl import load_workbook,Workbook

# Your email credentials
# IMAP stands for Internet Message Access Protocol
username = 'abhaybadwaik.eidiko@gmail.com'
password = 'cxfr lssm ayxq drjk'

# Set up the IMAP connection for Gmail
mail = imaplib.IMAP4_SSL("imap.gmail.com") # Corrected Gmail IMAP server address
mail.login(username, password)

# Select the mailbox you want to use
mail.select("inbox")

# Search for emails with the subject "Please Process The Data"
print("-------------------------------------------")
status, messages = mail.search(None, '(SUBJECT "Please Process The Data")')
# print(status)
# print(messages[0])
print("-------------------------------------------")
# Convert the result to a list of email IDs
email_ids = messages[0].split()
print("email ids-",email_ids)
# Iterate over the email IDs
for email_id in email_ids:
    # Fetch the email by ID
    status, msg_data = mail.fetch(email_id, "(RFC822)")
    print(msg_data)
    # Parse the email content
    for response_part in msg_data:
        if isinstance(response_part, tuple):
            msg = email.message_from_bytes(response_part[1])
            #print("---------------------------------------------------------")
            #print("msg:",msg)
            #print("---------------------------------------------------------")
            #Decode the email subject
            subject, encoding = decode_header(msg["Subject"])[0]
            #print(subject)
            if isinstance(subject, bytes):
                subject = subject.decode(encoding if encoding else "utf-8")
            # From whom the email is
            from_ = msg.get("From")
            #print(f"Subject: {subject}")
            #print(f"From: {from_}")

            # If the email message is multipart
            if msg.is_multipart():
                # Walk through the parts
                print("walk",msg.walk())
                for part in msg.walk():
                    # If the content type is multipart or the part is not an attachment, skip it
# print(part)
                    content_disposition = str(part.get("Content-Disposition"))
                    print("centent deposition",content_disposition)
                    if "attachment" in content_disposition:
                        # Get the attachment's filename
                        filename = part.get_filename()
                        print("file_name",filename)
                        if filename:
                            # Save the attachment to the current directory or specify a path
                            attachment_path = os.path.join(r'/home/bandaru/Desktop', filename)
                            if not os.path.isdir(r'/home/bandaru/Desktop'):
                                os.mkdir("GmailOperations")
                            with open(attachment_path, "wb") as f:
                                f.write(part.get_payload(decode=True))
                            print(f"Attachment {filename} saved.")
            else:
                # In case the email is not multipart
                content_type = msg.get_content_type()
                if content_type == "application/octet-stream":
                    filename = msg.get_filename()
                    if filename:
                        # Save the attachment to the current directory or specify a path
                        attachment_path = os.path.join(r'/home/bandaru/Desktop/GmailOperations/Gmail_Grades.xlsx' ,filename)
                        if not os.path.isdir(r'/home/bandaru/Desktop/GmailOperations/Gmail_Grades.xlsx'):
                            os.mkdir("GmailOperations")
                        with open(attachment_path, "wb") as f:
                            f.write(msg.get_payload(decode=True))
                        print(f"Attachment {filename} saved.")
mail.logout()
s = smtplib.SMTP('smtp.gmail.com', 587)
s.starttls()
s.login(username, password)
wb=load_workbook('/home/bandaru/Desktop/Gmail_Grades.xlsx')
sheet=wb['Sheet2']
headers=[cell.value for cell in sheet[1]]
print(headers)
table_data=[]
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(headers))}
    table_data.append(data)
print(table_data)
a=2
for j in table_data:
            Add=Workbook()
            sheet=Add.active
            sheet['A1'] = 'Id'
            sheet['B1'] = 'Name'
            sheet['C1'] = 'Mail_Ids'
            sheet['D1'] = 'Marks'
            sheet['E1'] = 'Results'
            sheet=Add.active
            sheet['A2'] = j['Id']
            sheet['B2'] = j['Name']
            sheet['C2'] = j['Mail_Ids']
            sheet['D2'] = j['Marks']
            if j['Marks']>=80:
                sheet['E2'] = 'A'
            elif 60<=j['Marks']<80:
                sheet['E2'] = 'B'
            elif  40 <= j['Marks'] <60:
                sheet['E2'] = 'C'
            else:
                sheet['E2'] = 'D'

            Add.save(f"/home/bandaru/Desktop/{j['Name']}_Grades.xlsx")
            Add.close()
            message = MIMEMultipart()
            message['From'] = username
            message['To'] = j['Mail_Ids']
            message['Subject'] = 'Welcome'
            # body of the email
            body = 'Welcome to Python...'
            message.attach(MIMEText(body, 'plain'))
            filename = f"{j['Name']}.xlsx"
            attachment = open(f"/home/bandaru/Desktop/{j['Name']}_Grades.xlsx",'rb')
            p = MIMEBase('application', 'octet-stream')
            p.set_payload(attachment.read())
            encoders.encode_base64(p)
            p.add_header('Content-Disposition', "attachment; filename= %s" % filename)
            message.attach(p)
            # sending the email
            # to_addrs = j['Mail_Ids']
            a=j['Mail_Ids']
            print(a)
            s.sendmail(username,a, message.as_string())
            # s.quit()

s.close()
# Logout and close the connection