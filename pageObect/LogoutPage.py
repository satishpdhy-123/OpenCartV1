from selenium.webdriver.common.by import By


class MyAccountPage:
    lnk_logout_page_xpath="(//a[normalize-space()='Logout'])[1]"

    def __init__(self,driver):
        self.driver = driver

    def Logout(self):
        self.driver.find_element(By.XPATH,self.lnk_logout_page_xpath).click()