from openpyxl import load_workbook
import mysql.connector

mydb=mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='786786'
)
print(mydb)
cursor=mydb.cursor()
# cursor.execute('CREATE DATABASE OFFICE')
cursor.execute('USE OFFICE')
# cursor.execute('CREATE TABLE DATA (emp_id INT, emp_name VARCHAR(255));')
mydb.commit()
print(mydb)

wb=load_workbook("/home/bandaru/Desktop/RandomTask.xlsx")
sheet=wb.active
headers = [cell.value for cell in sheet[1]]
print(sheet)
print(headers)
table_data=[]

for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(row))}
    table_data.append(data)
print(table_data)
for j in table_data:
    a = "INSERT INTO DATA (emp_id, emp_name) VALUES (%s, %s)"
    val = (j['emp_id'], j['emp_name'])
    cursor.execute(a, val)

cursor.execute("SELECT DISTINCT * FROM DATA")

data = cursor.fetchall()

input_id = input("Enter employee ID: ")
c=0
if input_id.isdigit():
    for each in table_data:
        if int(each['emp_id'])==int(input_id):
            print("Employee exists in DATABASE")
            c=1
            break
    if c==0:
        print("Employee does not exist in DATABASE")
else:
    print("Please enter employee ID, not name")

wb.save(r"/home/bandaru/Desktop/RandomTask.xlsx")
wb.close()
