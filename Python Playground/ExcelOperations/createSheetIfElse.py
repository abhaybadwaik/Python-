from openpyxl import load_workbook
wb = load_workbook(r"/home/bandaru/Desktop/ExcelPython/badshah.xlsx")
print(wb)
print(wb.sheetnames)
sh = input("Enter the sheet name: ")
if sh.lower() in wb.sheetnames:
    print("Alreay Exists BRo")
else:
    wb.create_sheet(sh)
wb.save(r"/home/bandaru/Desktop/badshah.xlsx")
wb.close()
