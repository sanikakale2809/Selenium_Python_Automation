from selenium.webdriver.common.by import By


class SwagLabCartPage:

    __checkOutBtn="//button[@id='checkout']"


    def __init__(self, driver):
        self.driver = driver


    def clickOnCheckoutBtn(self):
        self.driver.find_element(By.XPATH, self.__checkOutBtn).click()
