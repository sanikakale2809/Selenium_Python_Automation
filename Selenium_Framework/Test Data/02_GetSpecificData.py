import openpyxl

print("----Apr1-----")
workbook = openpyxl.load_workbook("C:\\Users\\Bhavesh\\Sanika\\PycharmProjects\\Selenium Project\\Selenium_Framework\\Test Data\\SwagLab.xlsx")
sh=workbook['Sheet1']

print(sh["A1"].value)
print(sh["B2"].value)
print(sh["Z1"].value)    # for wrong index returns none


# Row & col index start with 1

print("----Apr2---")
cellvalue1=sh.cell(1,1).value
print(cellvalue1)


cellvalue2=sh.cell(1,5).value
print(cellvalue2)