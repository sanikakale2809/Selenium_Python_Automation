import openpyxl

workbook = openpyxl.load_workbook("C:\\Users\\Bhavesh\\Sanika\\PycharmProjects\\Selenium Project\\Selenium_Framework\\Test Data\\SwagLab.xlsx")
sh=workbook['Sheet1']

# Read value from first cell (A1)
cellValue = sh.cell(2,3).value

# Convert to integer
int_value = int(cellValue)
print(int_value)
