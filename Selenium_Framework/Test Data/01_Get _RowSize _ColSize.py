import openpyxl


workbook = openpyxl.load_workbook("C:\\Users\\Bhavesh\\Sanika\\PycharmProjects\\Selenium Project\\Selenium_Framework\\Test Data\\SwagLab.xlsx")
sh=workbook['Sheet1']

rowSize=sh.max_row
print(rowSize)

colSize=sh.max_column
print(colSize)
