from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from fake_useragent import UserAgent
import json
import time

class ShopeeBrowser:
    def __init__(self, headless=False, timeout=30):
        self.timeout = timeout
        self.driver = self._create_driver(headless)
        self.wait = WebDriverWait(self.driver, timeout)
        self.ua = UserAgent()
        
    def _create_driver(self, headless):
        options = Options()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        if headless:
            options.add_argument('--headless')
            
        options.add_argument(f'user-agent={self.ua.random}')
        
        driver = webdriver.Chrome(options=options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        return driver
        
    def set_cookie(self, cookie_string):
        self.driver.get("https://shopee.co.id")
        time.sleep(2)
        
        cookies = cookie_string.split(';')
        for cookie in cookies:
            if '=' in cookie:
                key, value = cookie.strip().split('=', 1)
                self.driver.add_cookie({
                    'name': key,
                    'value': value,
                    'domain': '.shopee.co.id'
                })
                
        self.driver.refresh()
        time.sleep(3)
        
    def navigate_to(self, url):
        self.driver.get(url)
        time.sleep(3)
        
    def wait_for_element(self, by, value, timeout=None):
        if timeout is None:
            timeout = self.timeout
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            return None
            
    def click_element(self, by, value):
        element = self.wait_for_element(by, value)
        if element:
            self.driver.execute_script("arguments[0].click();", element)
            return True
        return False
        
    def get_element_text(self, by, value):
        element = self.wait_for_element(by, value)
        if element:
            return element.text
        return None
        
    def get_current_url(self):
        return self.driver.current_url
        
    def close(self):
        if self.driver:
            self.driver.quit()