import time
import pytest

from pageClasses.CheckOutYourInformation import SwagLabCheckOutPage
from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage
from utilityClasses.UtilityFile import CommonFunction
from pageClasses.YourCart import SwagLabCartPage
from pageClasses.CheckoutOverview import SwagLabCheckoutOverviewPage
from pageClasses.CheckoutComplete import SwagLabChekOutCompletePage


class TestSwagLabProduct:
    logger=CommonFunction.loggen()


    def test_verifyProductName(self,setup):
        driver = setup
        CommonFunction.loginToApp(driver)


        homeObj = SwagLabHomePage(driver)
        actBackpackProductName = homeObj.getBackpackProductName()
        expBackpackProductName = CommonFunction.getDataFromExcel(3,1)

        if actBackpackProductName == expBackpackProductName:
            self.logger.info("-----Act & Exp Product Name Match------")
            assert True

        else:
            self.logger.info("-----Act & Exp Product Name Not Match------")
            CommonFunction.captureSS(driver,"test_verifyProductName")
            assert False



    def test_verifyProductSize(self,setup):
        driver = setup

        CommonFunction.loginToApp(driver)
        homeObj = SwagLabHomePage(driver)
        actProductSize = homeObj.getAllProductSize()
        expProductSize = CommonFunction.getDataFromExcel(4,1)
        if actProductSize == expProductSize:
            self.logger.info("-----Act & Exp Product Size Match------")
            assert True
        else:
            self.logger.info("-----Act & Exp Product Size Not Match------")
            self.logger.info("--Act Result--"+str(actProductSize))
            self.logger.info("--Exp Product Size--"+ str(expProductSize))
            CommonFunction.captureSS(driver,"test_verifyProductSize")
            assert False



    def test_verifyProductPrice(self,setup):
        driver = setup
        CommonFunction.loginToApp(driver)
        homeObj = SwagLabHomePage(driver)
        actProductPrice = float(homeObj.getBackpackProductPrice())
        expProductPrice = float(CommonFunction.getDataFromExcel(5,1))
        if actProductPrice == expProductPrice:
            self.logger.info("-----Act & Exp Product Price Match------")
            assert True
        else:
            self.logger.info("-----Act & Exp Product Price Not Match------")
            self.logger.info("--Act Result--" + str(actProductPrice))
            self.logger.info("--Exp Product Price--"+ str(expProductPrice))
            CommonFunction.captureSS(driver,"test_verifyProductPrice")
            assert False



    def test_verifyProductTotalPrice(self,setup):
        driver = setup
        CommonFunction.loginToApp(driver)
        homeObj = SwagLabHomePage(driver)
        actTotalPrice = homeObj.getAllProductPrice()
        expTotalPrice = float(CommonFunction.getDataFromExcel(5,1))

        if actTotalPrice == expTotalPrice:
            self.logger.info("-----Act & Exp Total Price Match------")
            assert True
        else:
            self.logger.info("-----Act & Exp Total Price Not Match------")
            self.logger.info("--Act Result--" + str(actTotalPrice))
            self.logger.info("--Exp Total Price--" + str(expTotalPrice))
            CommonFunction.captureSS(driver,"test_verifyProductTotalPrice")
            assert False



    def test_E2E_Flow(self,setup):
        driver = setup
        CommonFunction.loginToApp(driver)

        homeObj = SwagLabHomePage(driver)
        time.sleep(2)
        homeObj.clickAddToCartButton()
        self.logger.info("---------Click on Add To Cart Button--------------")
        time.sleep(3)
        homeObj.clickOnShoppingCart()
        self.logger.info("---------Click on Shopping Card Button--------------")
        time.sleep(3)


        yourCart = SwagLabCartPage(driver)
        yourCart.clickOnCheckoutBtn()
        self.logger.info("---------Click on Checkout Btn--------------")
        time.sleep(3)

        checkOutInfo = SwagLabCheckOutPage(driver)
        checkOutInfo.enterFirstName(CommonFunction.getDataFromExcel(7,1))
        self.logger.info("------------Enter First Name--------------")
        checkOutInfo.enterLastName(CommonFunction.getDataFromExcel(7,2))
        self.logger.info("------------Enter Last Name--------------")
        checkOutInfo.enterPostalCode(CommonFunction.getDataFromExcel(7,3))
        self.logger.info("------------Enter Postal Code--------------")
        time.sleep(3)
        checkOutInfo.clickOnContinueBtn()
        self.logger.info("------------Enter Continue Btn--------------")
        time.sleep(3)


        checkOutOverview = SwagLabCheckoutOverviewPage(driver)
        checkOutOverview.clickOnFinishBtn()
        self.logger.info("------------Enter Finish Btn--------------")
        time.sleep(2)


        orderPlaced = SwagLabChekOutCompletePage(driver)
        actOrderPlaceMsg=orderPlaced.getOrderPlacedMsg()
        expOrderPlaceMsg=CommonFunction.getDataFromExcel(7,4)
        if actOrderPlaceMsg == expOrderPlaceMsg:
            self.logger.info("-----Act & Exp Order Placed Msg------")
            assert True
        else:
            self.logger.info("-----Act & Exp Order Placed Not Match------")
            self.logger.info("--Act Result--" + str(actOrderPlaceMsg))
            self.logger.info("--Exp Order Placed Msg--"+ str(expOrderPlaceMsg))
            CommonFunction.captureSS(driver,"test_verifyOrderPlacedMsg")
            assert False