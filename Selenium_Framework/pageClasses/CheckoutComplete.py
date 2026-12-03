from selenium.webdriver.common.by import By

class SwagLabChekOutCompletePage:

    __orderPlacedMsg="//h2[text()='Thank you for your order!']"


    def __init__(self, driver):
        self.driver = driver


    def getOrderPlacedMsg(self):
        actOrderPlacedMsg=self.driver.find_element(By.XPATH, self.__orderPlacedMsg).text
        return actOrderPlacedMsg
