import pyminizip
f1='/home/bandaru/Desktop/ZipOperations/passfile.txt'
f2='/home/bandaru/Desktop/ZipOperations/monali.txt'
f3='/home/bandaru/Desktop/ZipOperations/joker.txt'
file =[f1,f2,f3]
oup = '/home/bandaru/Desktop/ZipOperations/ZipZip.zip'
passwd = '786786'
cp = 5
pyminizip.compress_multiple(file,[], oup, passwd, cp)
print('Password protected file created successfully...')

