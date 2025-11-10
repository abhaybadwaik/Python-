import mysql.connector
mydb = mysql.connector.connect(
    host = "127.0.0.1",
    user = "root",
     password = "786786"
)
print(mydb)
# Creating an instance of 'cursor' class
# which is used to execute the 'SQL'
cursor = mydb.cursor()

# cursor.execute("CREATE DATABASE BADSHAH")
cursor.execute('USE BADSHAH')
# a='CREATE TABLE Student(Id int, Name varchar(50),age int)'
# cursor.execute('CREATE TABLE Student(Id int, Name varchar(50),age int)')
a='INSERT INTO Student(Id , Name,age ) VALUES (1231,"DON",69),(1225,"Chota Don",17)'
cursor.execute(a)
mydb.commit()

cursorObject = mydb.cursor()

#cursorObject.execute("CREATE DATABASE ge2")
cursorObject.execute("use ge2")
#a='create table emp1(id int, name varchar(25))'
# cursorObject.execute(a)
b='insert into emp1 (id,name) values (101,"monali"),(102,"pratik")'
# cursorObject.execute(b)
c='ALTER TABLE emp1 ADD age int'
# cursorObject.execute(c)
d='ALTER TABLE emp1 ADD COLUMN salary int,ADD COLUMN desig varchar(20)'
# cursorObject.execute(d)
e='update emp1 set age=22,salary=10000 where id=101'
# cursorObject.execute(e)
f='update emp1 set age=23,salary=20000 where id=102'
mydb.commit()
h='select * from emp1 where salary>15000 and age>20'
cursorObject.execute(h)
m=cursorObject.fetchall()
print(m)
i='select * from emp1 where name not like "%k" '
cursorObject.execute(i)
n=cursorObject.fetchall()
print(n)