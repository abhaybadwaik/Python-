import os
from datetime import date
import shutil
x=date.today()
d=x.today()
m=x.strftime('%B')
y=x.year

p1='/home/bandaru/Desktop'
p2=p1+'/'+str(x)+'.txt'
p3='/home/bandaru/Desktop/EIDIKO'
p4=os.path.join(p3,str(y))
p5=os.path.join(p4,str(m))
p6=os.path.join(p5,str(d))

if os.path.exists(p3):
    print('EIDIKO Folder ALready Exist')
else:
    os.mkdir(p3)
    print('EIDIKO Folder Created')

if os.path.exists(p4):
    print('Year Folder Already Exist')
else:
    os.mkdir(p4)
    print('Year Folder Created')

if os.path.exists(p5):
    print('Month Folder Already Exist')
else:
    os.mkdir(p5)
    print('Month Folder Created')

if os.path.exists(p6):
    print('Day Folder Already Exist')
else:
    os.mkdir(p6)
    print('Day Folder Created')

if os.path.exists(p2):
     print('File already Already exist')
else:
    file = open(p2,'w')
    print('File created successfully')
try:
    a=shutil.move(p2,p6)
except:
    print('File Moved Successfully')

