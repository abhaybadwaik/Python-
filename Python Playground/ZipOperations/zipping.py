from zipfile import ZipFile
import os
f1 = "/home/bandaru/Desktop/ZipOperations/zipping/fole1.txt"
f2 = "/home/bandaru/Desktop/ZipOperations/zipping/fole2.txt"
f3 = "/home/bandaru/Desktop/ZipOperations/zipping/fole3.txt"
files=[f1,f2,f3]
with ZipFile("/home/bandaru/Desktop/ZipOperations/zipping/example.zip",'w') as obj:
    for file in files:
        obj.write(file,arcname=os.path.basename(file))
print("Zipped")