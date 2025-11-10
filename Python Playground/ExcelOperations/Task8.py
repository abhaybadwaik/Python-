from openpyxl import load_workbook
wb=load_workbook("/home/bandaru/Desktop/ExcelPython/Interest_Calculation.xlsx")
print(wb)
sheet=wb['Sheet1']
headers=[cell.value for cell in sheet[1]]
print(headers)
table_data=[]

for row in sheet.iter_rows(min_row=2,max_row=sheet.max_row,max_col=sheet.max_column):
    data={headers[i]:row[i].value for i in range(len(headers))}
    table_data.append(data)
print(table_data)
sheet['G1'] = 'Interest1'
sheet['H1'] = 'TotalAmount1'
sheet['I1'] = 'Interest2'
sheet['J1'] = 'TotalAmount2'
sheet['K1'] = 'Interest3'
sheet['L1'] = 'TotalAmount3'

k=2
for j in table_data:
    # sheet['G' + str(k)] = (j['Salary']*j ['Year1']*1)/100
    sheet['G' + str(k)] = int((j['Salary'] * j['Year1'] * 1) / 100)
    sheet['H' + str(k)] = int(j['Interest1']+j['Salary'])
    sheet['I' + str(k)] = int(j['TotalAmount1']* j['Year2'] * 1 / 100)
    sheet['J' + str(k)] = int(j['Interest2'] +j['TotalAmount1'])
    sheet['K' + str(k)] = int(j['TotalAmount2']* j['Year3'] * 1 / 100)
    sheet['L' + str(k)] = int(j['Interest3'] + j['TotalAmount2'])

    k+=1

wb.save("/home/bandaru/Desktop/ExcelPython/Interest_Calculation.xlsx")
wb.close()