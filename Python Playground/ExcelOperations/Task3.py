from openpyxl import Workbook
import os
import json

path = "/home/bandaru/Desktop/ExcelPython/TodaysPrice"
files = os.listdir(path)
print(files)
wb = Workbook()
sheet = wb.active
# ws = wb.create_sheet(title=city_name)
sheet.append(["Code", "Weight", "Price", "Name"])
for file_name in files:
    file_path = path + '/' + file_name
    file = open(file_path, 'r')
    data = json.loads(file.read())
    city_name = file_name[:-5] #i did this line is to remove extension for .json

    for item in data['Vegitables']:
        sheet.append([item['Code'], item['Weight'], item['Price'], item['Name']])

wb.save("/home/bandaru/Desktop/ExcelPython/Task3.xlsx")
wb.close()









