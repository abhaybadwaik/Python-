import openpyxl

wb = openpyxl.load_workbook('/home/bandaru/Desktop/ExcelPython/task7.xlsx')
ws = wb.active

workbooks = {
    'add': openpyxl.Workbook(),
    'sub': openpyxl.Workbook(),
    'mul': openpyxl.Workbook(),
    'div': openpyxl.Workbook()
}
for operation, workbook in workbooks.items():
    sheet = workbook.active
    sheet.append(['col1', 'col2', 'operator', 'result'])
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)
    if len(row) >= 3:
        col1, col2, operator = row[:3]
        result = None
        if operator == 'add':
            result = col1 + col2
            workbooks['add'].active.append([col1, col2, operator, result])
        elif operator == 'sub':
            result = col1 - col2
            workbooks['sub'].active.append([col1, col2, operator, result])
        elif operator == 'mul':
            result = col1 * col2
            workbooks['mul'].active.append([col1, col2, operator, result])
        elif operator == 'div':
            result = col1 / col2
            workbooks['div'].active.append([col1, col2, operator, result])
workbooks['add'].save('/home/bandaru/Desktop/ExcelPython/task7_add.xlsx')
workbooks['sub'].save('/home/bandaru/Desktop/ExcelPython/task7_sub.xlsx')
workbooks['mul'].save('/home/bandaru/Desktop/ExcelPython/task7_mul.xlsx')
workbooks['div'].save('/home/bandaru/Desktop/ExcelPython/task7_div.xlsx')
