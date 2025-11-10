import openpyxl
wb=openpyxl.Workbook()
wb.save(r"/home/bandaru/Desktop/New.xlsx")

sheet =wb.active
for row in sheet.iter_rows(min_row=1, max_row=10, min_col=1, max_col=5, values_only=True):
    print()
wb.close()