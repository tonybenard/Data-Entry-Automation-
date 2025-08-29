from selenium import webdriver
from selenium.webdriver.common.by import By
import time


class AutomateEntry:
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(self.chrome_options)


    def input_data(self, price, address, link):
        self.driver.get("https://docs.google.com/forms/d/e/1FAIpQLSeST5fWXmCxojr00M2tXpprCa_bfPBDnFdWEyr_QZ0jjwuVpQ/viewform?usp=header")
        time.sleep(5)
        enter_address = self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
        enter_address.send_keys(address)
        enter_price =  self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
        enter_price.send_keys(price)
        enter_link = self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
        enter_link.send_keys(link)
        submit_data = self.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
        submit_data.click()



