import os

from pageObect.HomePage import HomePage
from pageObect.LoginPage import LoginPage
from utilities.customlogger import LogGen
from utilities.readproperties import ReadConfig


class TestLogin:
    baseUrl=ReadConfig.getApplicationUrl()
    logger=LogGen.loggen()
    user=ReadConfig.getUserEmail()
    password=ReadConfig.getPassword()
    def test_login(self,setup):
        self.driver=setup
        self.logger.info("******* Starting test_002_login **********")

        self.driver.get(self.baseUrl)
        self.driver.maximize_window()

        self.hp=HomePage(self.driver)
        self.hp.my_account_page()
        self.hp.login_page()

        self.lp=LoginPage(self.driver)
        self.lp.setemail(self.user)
        self.lp.setpassword(self.password)
        self.lp.ClickLogin()
        self.logger.info("******* test_002_login **********")

        self.targetpage=self.lp.ismyaccountpageexist()
        if self.targetpage==True:
            assert True
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir)+"\\screenshots\\" + "test_login")
            assert False
        self.driver.close()
        self.logger.info("******* test_002_login **********")




