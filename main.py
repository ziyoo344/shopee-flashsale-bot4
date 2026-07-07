import json
import os
import sys
import time
from datetime import datetime
from colorama import init, Fore, Style
import pyfiglet
from utils.browser import ShopeeBrowser
from utils.order import OrderProcessor
from utils.checker import StockChecker
from utils.logger import Logger

init(autoreset=True)

class FlashSaleBot:
    def __init__(self):
        self.config = self.load_config()
        self.logger = Logger()
        self.browser = None
        self.order = None
        self.checker = None
        self.running = True
        
    def load_config(self):
        with open('config.json', 'r') as f:
            return json.load(f)
    
    def load_env(self):
        from dotenv import load_dotenv
        load_dotenv()
        cookie = os.getenv('SHOPEE_COOKIE')
        product_url = os.getenv('PRODUCT_URL')
        
        if not cookie or not product_url:
            self.logger.error("Cookie atau Product URL tidak ditemukan di .env")
            sys.exit(1)
            
        return cookie, product_url
    
    def display_banner(self):
        banner = pyfiglet.figlet_format("SHOPEE BOT")
        print(Fore.CYAN + banner)
        print(Fore.YELLOW + "=" * 50)
        print(Fore.GREEN + "Auto Order Flash Sale - Termux Edition")
        print(Fore.WHITE + f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(Fore.YELLOW + "=" * 50)
        
    def initialize_components(self, cookie, product_url):
        self.logger.info("Menginisialisasi komponen...")
        
        self.browser = ShopeeBrowser(
            headless=self.config['headless'],
            timeout=self.config['timeout']
        )
        
        self.browser.set_cookie(cookie)
        self.browser.navigate_to(product_url)
        
        self.checker = StockChecker(self.browser, self.logger)
        self.order = OrderProcessor(self.browser, self.logger, self.config)
        
        self.logger.success("Semua komponen siap!")
        
    def main_loop(self):
        self.logger.info("Memulai monitoring flash sale...")
        
        while self.running:
            try:
                stock_info = self.checker.check_stock()
                
                if stock_info['available']:
                    self.logger.warning(f"Stock tersedia! {stock_info['quantity']} unit tersisa")
                    
                    if self.order.auto_order():
                        self.logger.success("Order berhasil! Cek aplikasi Shopee.")
                        self.running = False
                        break
                    else:
                        self.logger.error("Order gagal, mencoba lagi...")
                else:
                    current_time = datetime.now().strftime("%H:%M:%S")
                    print(Fore.CYAN + f"[{current_time}] Mengecek stok...", end='\r')
                    
                time.sleep(self.config['delay_between_checks'])
                
            except KeyboardInterrupt:
                self.logger.warning("Bot dihentikan oleh user")
                self.running = False
                break
            except Exception as e:
                self.logger.error(f"Error: {str(e)}")
                time.sleep(2)
                
    def cleanup(self):
        self.logger.info("Membersihkan sumber daya...")
        if self.browser:
            self.browser.close()
        self.logger.success("Bot selesai!")
        
    def run(self):
        try:
            self.display_banner()
            cookie, product_url = self.load_env()
            self.initialize_components(cookie, product_url)
            self.main_loop()
            
        except Exception as e:
            self.logger.critical(f"Fatal error: {str(e)}")
            
        finally:
            self.cleanup()

if __name__ == "__main__":
    bot = FlashSaleBot()
    bot.run()