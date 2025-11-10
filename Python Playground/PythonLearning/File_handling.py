# Replace 'path/to/your/file.txt' with your actual file path
# data = open('/home/bandaru/data.json' ,'r')
# #content = data.read()
# print(data.read())
# data.close()

# data = open('/home/bandaru/data.json','r')
# result = data.readlines()
# print(result)
#
# #WRITE IN FILE HANDLING IN PYTHON OKAY
# data=open('/home/bandaru/data.json','w')
# content = data.write("this is new data to mymost lovable json file okay")
# print(content)

# #
# Open the file in append mode and write to it
# data = open('/home/bandaru/hello.txt', 'a')
# data.write("\nAppended the json file okay")
# data.close()
#
# # # Reopen the file in read mode to display its contents
# data = open('/home/bandaru/hello.txt', 'r')
# print(data.read())
# data.close()
# #
# #
#
with open('../Selenium/hello.txt', 'r') as file:
    content = file.read()
    print(content)

















