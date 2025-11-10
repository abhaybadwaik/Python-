import mysql.connector
from openpyxl import load_workbook

mydb= mysql.connector.connect(
    host='localhost',
    user='root',
    password='786786'
)
print(mydb)

cursor = mydb.cursor()
cursor.execute("use DBtask1")
wb=load_workbook("/home/bandaru/Desktop/DatabaseOp/Grades.xlsx")
print(wb)
sheet=wb['Sheet1']
print(sheet)
headers=[cell.value for cell in sheet[1]]
print(headers)
table_data=[]
table_data1=[]
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(headers)) }
    table_data.append(data)
print(table_data)

k = 2
for j in table_data:
    x = "insert into student (Id,Name,Marks,Result) values (%s,%s,%s,%s)"
    val = (j['Id'], j['Name'], j['Marks'], j['Result'])
    cursor.execute(x, val)

    if j['Marks'] > 90:
        sheet['D' + str(k)] = 'A'
    elif j['Marks']> 80:
        sheet['D' + str(k)] = 'B'
    elif j['Marks']> 70:
        sheet['D' + str(k)] = 'C'
    elif j['Marks']> 60:
        sheet['D' + str(k)] = 'D'
    elif j['Marks']< 50:
        sheet['D' + str(k)] = 'F'
    k += 1
heads=[cell.value for cell in sheet[1]]
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
           data1={heads[i]:row[i].value for i in range(len(heads)) }
           table_data1.append(data1)
           print(table_data1)
for each in table_data1:
    q = "insert into student (Id,Name,Marks,Result) values (%s,%s,%s,%s)"
    val1 = (j['Id'], j['Name'], j['Marks'], j['Result'])
    cursor.execute(q, val1)                                                 


mydb.commit()
wb.save("/home/bandaru/Desktop/DatabaseOp/Grades.xlsx")
wb.close()

