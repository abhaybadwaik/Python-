import mysql.connector

mydb = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='786786',
    database='ABHAY'
)
print(mydb)

cursor = mydb.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS TRAIN (
    Mobile_Number VARCHAR(15),
    Name VARCHAR(255),
    Age INT,
    Distance FLOAT,
    Status VARCHAR(50)
)
''')
mydb.commit()
print("Table created successfully")

cursor.close()
mydb.close()
print("MySQL connection is closed")

from openpyxl import load_workbook
wb=load_workbook("/home/bandaru/Desktop/DatabaseOp/irctc.xlsx")
print(wb)
sheet=wb['Sheet2']
print(sheet)
headers=[cell.value for cell in sheet[2]]
print(headers)
table_data=[]
table_data1=[]
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(headers)) }
    table_data.append(data)
print(table_data)
