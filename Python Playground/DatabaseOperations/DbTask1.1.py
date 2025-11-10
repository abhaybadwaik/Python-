import mysql.connector
mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="786786",
    database="DB"
)
cursor = mydb.cursor()

import openpyxl
from openpyxl import load_workbook, Workbook
wb = load_workbook("/home/bandaru/Desktop/DatabaseOp/Grades.xlsx")
sheet = wb['Sheet1']
headers = [cell.value for cell in sheet[1]]
print(headers)
table_data = []
for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row, max_col=sheet.max_column):
    data = {headers[i]: row[i].value for i in range(len(headers))}
    table_data.append(data)
print(table_data)

for j in table_data:
    a = "INSERT INTO grades (Id, Name, Marks, Result) VALUES (%s, %s, %s, %s)"
    val = (j['Id'], j['Name'], j['Marks'], j['Result'])
    cursor.execute(a, val)

cursor.execute("SELECT DISTINCT * FROM grades")

data = cursor.fetchall()
k=2
for j in data:
    print(j)
    if int(j[2]) > 90:
        sheet['D' + str(k)] = 'A'
        x = "UPDATE grades SET Result='A' WHERE Marks > 90"
        cursor.execute(x)
    elif j[2]> 80:
        sheet['D' + str(k)] = 'B'
        x = "UPDATE grades SET Result='B' WHERE Marks > 80"
        cursor.execute(x)
    elif j[2]> 70:
        sheet['D' + str(k)] = 'C'
        y = "UPDATE grades SET Result='C' WHERE Marks > 70"
        cursor.execute(y)
    elif j[2]> 60:
        sheet['D' + str(k)] = 'D'
        y = "UPDATE grades SET Result='D' WHERE Marks > 60"
        cursor.execute(y)
    elif j[2]< 50:
        sheet['D' + str(k)] = 'F'
        z = "UPDATE grades SET Result='F' WHERE Marks < 50"
        cursor.execute(z)

    k += 1

mydb.commit()
wb.save("/home/bandaru/Desktop/DatabaseOp/Grades.xlsx")
wb.close()

