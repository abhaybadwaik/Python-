import openpyxl
path = "/home/bandaru/Desktop/ExcelPython/SheetCreationViaCode.xlsx"
obj = openpyxl.load_workbook(path)
print(obj.sheetnames)
# obj.create_sheet('Abhay')
# obj.create_sheet('Akshat')
# obj.create_sheet('Sabitree')
# obj.create_sheet('Abhishek')
print(obj.sheetnames)
a = input("Enter the name of the sheet to create: ")
if a[0:1].lower() + a[1:].lower() in [sheet.lower() for sheet in obj.sheetnames]:
    print("Sheet already exists.")
else:
    obj.create_sheet(a[0:1].upper() + a[1:].lower())
    print("Sheet created:", obj.sheetnames)
obj.save(path)
obj.close()
