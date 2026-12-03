from selenium.webdriver.common.by import By


class SwagLabHomePage:

    #1: declare variable/webelements as class variables with private access modifier
    __logoText="//div[@class='app_logo']"
    __backpackProductName="//div[text()='Sauce Labs Backpack']"
    __allProduct="//div[@class='inventory_item_name ']"
    __backpackProductPrice="//div[@class='inventory_item_price'][1]"
    __allProductPrice = "//div[@class='inventory_item_price']"
    __addToCart="//button[text()='Add to cart'][1]"
    __cartLink="//a[@class='shopping_cart_link']"


    #2: create constructor of class to initialize driver
    def __init__(self, driver):
        self.driver = driver

    #3: create methods to perform action on webelements

    def getLogoText(self):
        actLogoText=self.driver.find_element(By.XPATH, self.__logoText).text
        return actLogoText

    def getBackpackProductName(self):
        actBackpackProductName=self.driver.find_element(By.XPATH, self.__backpackProductName).text
        return actBackpackProductName

    def getAllProductSize(self):
        allProductsAddress = self.driver.find_elements(By.XPATH, self.__allProduct)
        productSize = len(allProductsAddress)
        return productSize

    def getBackpackProductPrice(self):
        price = self.driver.find_element(By.XPATH, self.__backpackProductPrice).text   #  $29.99
        price=price[1:]   #  29.99
        return price


    def getAllProductPrice(self):
        allProductPrice = self.driver.find_elements(By.XPATH, self.__allProductPrice)

        totalPrice = 0
        for eachProductPrice in allProductPrice:
            s1=eachProductPrice.text       # $29.99
            s1=s1[1:]                      # 29.99    remove $ sign from price
            s1=float(s1)                   # Convert Str into Float
            totalPrice=totalPrice+s1

            return totalPrice


    def clickAddToCartButton(self):
        self.driver.find_element(By.XPATH, self.__addToCart).click()


    def clickOnShoppingCart(self):
        self.driver.find_element(By.XPATH, self.__cartLink).click()
