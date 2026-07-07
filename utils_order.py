from selenium.webdriver.common.by import By
import re

class StockChecker:
    def __init__(self, browser, logger):
        self.browser = browser
        self.logger = logger
        self.last_known_stock = 0
        
    def check_stock(self):
        try:
            stock_info = {'available': False, 'quantity': 0}
            
            stock_selectors = [
                "//div[contains(@class, 'stock')]//span",
                "//span[contains(@class, 'quantity')]",
                "//div[contains(text(), 'Stok')]"
            ]
            
            for selector in stock_selectors:
                element = self.browser.wait_for_element(By.XPATH, selector)
                if element:
                    text = element.text
                    numbers = re.findall(r'\d+', text)
                    if numbers:
                        stock = int(numbers[0])
                        stock_info['quantity'] = stock
                        stock_info['available'] = stock > 0
                        return stock_info
                        
            price_selectors = [
                "//span[contains(@class, 'price')]//span",
                "//div[contains(@class, 'product-price')]"
            ]
            
            for selector in price_selectors:
                element = self.browser.wait_for_element(By.XPATH, selector)
                if element:
                    text = element.text
                    if 'Tersedia' in text or 'Stok' in text:
                        stock_info['available'] = True
                        return stock_info
                        
            return stock_info
            
        except Exception as e:
            self.logger.error(f"Error check stock: {str(e)}")
            return {'available': False, 'quantity': 0}