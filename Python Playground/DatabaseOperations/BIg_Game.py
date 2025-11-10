from zipfile import ZipFile
from openpyxl import load_workbook
import mysql.connector
with ZipFile(r"/home/bandaru/Desktop/Selenium/Data.zip","r") as zobj:
    zobj.printdir()
    zobj.extractall("/home/bandaru/Desktop/Selenium")

mydb=mysql.connector.connect(
    host="127.0.0.1" ,
    user="root",
    password="786786" ,
    database="DB"
)
print(mydb)
cursor=mydb.cursor()
wb=load_workbook("/home/bandaru/Desktop/Selenium/Data/Exam_Data.xlsx")
sheet=wb['Sheet1']
headers=[cell.value for cell in sheet[1]]
table_data=[]
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(headers))}
    table_data.append(data)
print(table_data)
txt = open("/home/bandaru/Desktop/Selenium/Data/Student_Data.txt")
txt1 = txt.read()
print(txt1)
x=txt1.split("\n")
a=x.pop(7)
print(x)
data=[]
for i in x:
    k=i[4:12]
    data.append(k)
print(data)
y=0
for j in table_data:
        cursor.execute(f'select * from boy where S_ID={j["S_ID"]}')
        cursor.fetchall()
        if cursor.rowcount==0:
            a="insert into boy (S_ID,Name,Tel,Eng,Maths,Science,Social) values(%s,%s,%s,%s,%s,%s,%s)"
            val=(j['S_ID'],data[y],j['Tel'],j['Eng'],j['Maths'],j['Science'],j['Social'])
            cursor.execute(a,val)
        y+=1
cursor.execute("select  * from boy")
data1=cursor.fetchall()
for e in data1:
    cursor.execute("update boy set Total = Tel+Eng+Maths+Science+Social")
    cursor.execute("update boy set Avg=Total/5")

cursor.execute("select  * from boy")
d=cursor.fetchall()
print(d)
mydb.commit()