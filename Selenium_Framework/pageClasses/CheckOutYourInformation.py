from selenium.webdriver.common.by import By


class SwagLabCheckOutPage:

    __firstName="//input[@id='first-name']"
    __lastName="//input[@id='last-name']"
    __postalCode="//input[@id='postal-code']"
    __ctnBtn="//input[@id='continue']"


    def __init__(self, driver):
        self.driver = driver


    def enterFirstName(self,fnValue):
        self.driver.find_element(By.XPATH, self.__firstName).send_keys(fnValue)


    def enterLastName(self,lnValue):
        self.driver.find_element(By.XPATH, self.__lastName).send_keys(lnValue)


    def enterPostalCode(self,pValue):
        self.driver.find_element(By.XPATH, self.__postalCode).send_keys(pValue)


    def clickOnContinueBtn(self):
        self.driver.find_element(By.XPATH, self.__ctnBtn).click()