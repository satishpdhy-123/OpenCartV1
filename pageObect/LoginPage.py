from selenium.webdriver.common.by import By


class LoginPage:
    textbox_email_id="input-email"
    textbox_password_name="password"
    button_login_xpath="//input[@value='Login']"
    msg_myaccount_xpath="//h2[text()='My Account']"

    def __init__(self,driver):
        self.driver = driver

    def setemail(self,email):
        self.driver.find_element(By.ID,self.textbox_email_id).send_keys(email)
    def setpassword(self,pwd):
        self.driver.find_element(By.NAME,self.textbox_password_name).send_keys(pwd)
    def ClickLogin(self):
        self.driver.find_element(By.XPATH,self.button_login_xpath).click()
    def ismyaccountpageexist(self):
        try:

            return self.driver.find_element(By.XPATH,self.msg_myaccount_xpath).is_displayed()
        except:
            return False



