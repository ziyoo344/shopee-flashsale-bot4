from datetime import datetime
from colorama import Fore, Style
import os

class Logger:
    def __init__(self):
        self.log_file = "assets/log.txt"
        os.makedirs("assets", exist_ok=True)
        
    def _write_log(self, level, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry)
            
    def info(self, message):
        print(Fore.CYAN + f"[INFO] {message}")
        self._write_log("INFO", message)
        
    def success(self, message):
        print(Fore.GREEN + f"[SUCCESS] {message}")
        self._write_log("SUCCESS", message)
        
    def warning(self, message):
        print(Fore.YELLOW + f"[WARNING] {message}")
        self._write_log("WARNING", message)
        
    def error(self, message):
        print(Fore.RED + f"[ERROR] {message}")
        self._write_log("ERROR", message)
        
    def critical(self, message):
        print(Fore.RED + Style.BRIGHT + f"[CRITICAL] {message}")
        self._write_log("CRITICAL", message)