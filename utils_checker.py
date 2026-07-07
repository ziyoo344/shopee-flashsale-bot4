from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
import time
import re

class OrderProcessor:
    def __init__(self, browser, logger, config):
        self.browser = browser
        self.logger = logger
        self.config = config
        self.ordered = False
        
    def auto_order(self):
        self.logger.info("Memulai proses order...")
        
        try:
            if not self._click_buy_now():
                self.logger.error("Tombol Beli Sekarang tidak ditemukan")
                return False
                
            time.sleep(1.5)
            
            if not self._select_variant():
                self.logger.warning("Tidak ada varian, lanjut...")
                
            time.sleep(1)
            
            if not self._click_checkout():
                self.logger.error("Tombol Checkout tidak ditemukan")
                return False
                
            time.sleep(1.5)
            
            if self.config['payment_method'].lower() == 'gopay':
                if not self._select_gopay():
                    self.logger.warning("Gopay tidak tersedia, lanjut...")
                    
            time.sleep(1)
            
            if not self._click_order():
                self.logger.error("Tombol Pesan tidak ditemukan")
                return False
                
            self.ordered = True
            self.logger.success("Order berhasil diproses!")
            return True
            
        except Exception as e:
            self.logger.error(f"Error saat order: {str(e)}")
            return False
            
    def _click_buy_now(self):
        selectors = [
            "//button[contains(text(), 'Beli Sekarang')]",
            "//button[contains(@class, 'shopee-button-solid')]",
            "//div[contains(@class, 'btn-buy')]"
        ]
        
        for selector in selectors:
            if self.browser.click_element(By.XPATH, selector):
                return True
                
        return False
        
    def _select_variant(self):
        try:
            variant_selectors = [
                "//div[contains(@class, 'variant')]//button",
                "//div[contains(@class, 'sku')]//div[contains(@class, 'selected')]",
                "//div[contains(@data-sku, 'sku')]"
            ]
            
            for selector in variant_selectors:
                elements = self.browser.driver.find_elements(By.XPATH, selector)
                if elements:
                    for element in elements:
                        if not 'selected' in element.get_attribute('class'):
                            self.browser.driver.execute_script("arguments[0].click();", element)
                            time.sleep(0.3)
                            return True
                            
            return False
            
        except:
            return False
            
    def _click_checkout(self):
        selectors = [
            "//button[contains(text(), 'Checkout')]",
            "//div[contains(@class, 'checkout-btn')]",
            "//a[contains(@href, 'checkout')]"
        ]
        
        for selector in selectors:
            if self.browser.click_element(By.XPATH, selector):
                return True
                
        return False
        
    def _select_gopay(self):
        selectors = [
            "//div[contains(@class, 'gopay')]",
            "//span[contains(text(), 'Gopay')]",
            "//label[contains(@for, 'gopay')]"
        ]
        
        for selector in selectors:
            if self.browser.click_element(By.XPATH, selector):
                time.sleep(0.5)
                return True
                
        return False
        
    def _click_order(self):
        selectors = [
            "//button[contains(text(), 'Pesan')]",
            "//button[contains(text(), 'Order')]",
            "//button[contains(@class, 'btn-pesan')]"
        ]
        
        for selector in selectors:
            if self.browser.click_element(By.XPATH, selector):
                return True
                
        return False