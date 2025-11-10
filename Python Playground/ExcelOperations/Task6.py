from openpyxl import load_workbook
from datetime import datetime,timedelta

x=datetime(2025,12,17,10,00,00)

wb=load_workbook('/home/bandaru/Desktop/ExcelPython/Scheduling_Interview.xlsx')
sheet=wb['Sheet1']
print(sheet)
headers=[cell.value for cell in sheet[1]]
print(headers)
table_data=[]
for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(row))}
    table_data.append(data)
print(table_data)

k=2
for j in table_data:
    if x.hour == 13:
        x = datetime(x.year, x.month, x.day, 14, 00)  # Jump to 2 PM
    elif x.hour == 17 and x.minute < 30:
        x = datetime(x.year, x.month, x.day, 17, 30)  # Set to 5:30 PM regardless of minutes
    elif x.hour == 19:
        x = datetime(x.year, x.month, x.day+1, 10, 00)  # Jump to next day at 10 AM

    sheet['B' + str(k)] = x
    timeAdd = timedelta(minutes=15)
    x = x + timeAdd
    k+=1

wb.save('/home/bandaru/Desktop/ExcelPython/Scheduling_Interview.xlsx')
wb.close()