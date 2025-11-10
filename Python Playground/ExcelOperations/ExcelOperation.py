from openpyxl import load_workbook
wb = load_workbook(r"/home/bandaru/Desktop/ExcelPython/ExcelOP.xlsx")
print(wb)
print(wb.sheetnames)

wb.create_sheet("Abhay")
wb.create_sheet("Rajeev")
print(wb.sheetnames)

#Accessing Abhay Sheet By Name
sheet=wb['Abhay'] #set a value in cell A1
sheet['A1']='ABHAY ExcelOperations'
#
#rename the sheet "Abhay"to New Abhay
sheet= wb['Abhay'] # #Access the sheet named "Abhay"
sheet.title = "New Abhay"
#Rename the sheet
print(wb.sheetnames)

sheet =wb["Rajeev"]
sheet['B1']='SHREYASH BADSHAH'

#SAve the workbook
wb.save(r'/home/bandaru/Desktop/ExcelOP.xlsx')
wb.close()