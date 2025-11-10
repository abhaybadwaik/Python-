from openpyxl import load_workbook
wb = load_workbook(r'/home/bandaru/Desktop/ExcelPython/badshah.xlsx')
print(wb)
# print(wb.sheetnames)

#creating the sheet
wb.create_sheet('Diljeet')
wb.create_sheet('taylor')
print(wb.sheetnames)

#aceessing sheet Diljeet by name and also seet value to it
sheet=wb['Diljeet']
sheet['A1']="Punjabi"
wb.save(r'/home/bandaru/Desktop/badshah.xlsx')
wb.close()