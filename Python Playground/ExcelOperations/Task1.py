from openpyxl import load_workbook
wb=load_workbook("/home/bandaru/Desktop/ExcelPython/Task1.xlsx")
print(wb)

sheet=wb['Sheet4']
print(sheet)
headers=[cell.value for cell in sheet[1]]
print(headers)
table_data=[]

for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(row))}
    table_data.append(data)
print(table_data)
i=2
for j in table_data:

    sheet['C'+str(i)]=j['c1']+j['c2']
    i+=1
wb.save("/home/bandaru/Downloads/Task1.xlsx")
wb.close()







