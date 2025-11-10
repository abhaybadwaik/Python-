from openpyxl import load_workbook
wb = load_workbook("/home/bandaru/Desktop/ExcelPython/Task2.xlsx")
print(wb)
for sheet_name in wb.sheetnames:
    sheet = wb[sheet_name]
    print(sheet_name)

    headers = [cell.value for cell in sheet[1]]
    print(headers)

    table_data = []
    for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row, max_col=sheet.max_column):
        data = {headers[i]: row[i].value for i in range(len(row))}
        table_data.append(data)
    print(table_data)

    i = 2
    for j in table_data:
        if sheet_name == 'add':
            result = j['c1'] + j['c2']
        elif sheet_name == 'sub':
            result = j['c1'] - j['c2']
        elif sheet_name == 'div':
            result = j['c1'] / j['c2'] if j['c2'] != 0 else 'Error hai Bhai'
        elif sheet_name == 'mul':
            result = j['c1'] * j['c2']
        elif sheet_name == 'mod':
            result = j['c1'] % j['c2']

        sheet['C' + str(i)] = result
        i += 1
wb.save("/home/bandaru/Downloads/Task2.xlsx")
wb.close()
