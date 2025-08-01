#!/usr/bin/env python

"""get_my_ip.py: Grabs my IP address from and external API."""
__author__ = "Rob Kraus"
__copyright__ = "Copyright 2025, Vulnerex, LLC"
__credits__ = ["Rob Kraus"]
__license__ = "GPL"
__version__ = "1.0.0"
__maintainer__ = "Rob Kraus"
__email__ = "rob@vulnerex.com"
__status__ = "Production"

### Imports
from datetime import datetime
from colorama import init, Fore, Style
import os
import requests

# initialize colorama
init()

def get_my_ip():
    print(Fore.GREEN +"Obtaining IP Address..." + Style.RESET_ALL)
    try:
        response = requests.get("https://api.ipify.org?format=json")
        ip_address = response.json()["ip"]
        print(Fore.GREEN + f"\nIP Address is currently: {ip_address}\n" + Style.RESET_ALL)
        return ip_address
    except Exception as e:
        print(Fore.RED +f"Error: {e}" + Style.RESET_ALL)
        return None

# log my ip address to a file
def log_address(ip_address):
    print(Fore.GREEN + "Saving IP Address to a file..." + Style.RESET_ALL)
    try:
        with open("my_ip_address.txt", "a", encoding="utf-8") as log_file:
            current_time = datetime.now()
            timestamp_string = current_time.strftime("%Y-%m-%d %H:%M:%S")
            log_file.write(f"{timestamp_string} - {ip_address} \n")
            print(Fore.GREEN + f"IP Address saved to file: {log_file.name}\n" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

#open file and print contents
def print_addresses():
    print(Fore.GREEN + "Opening file to print contents...\n" + Style.RESET_ALL)
    try:
        with open("my_ip_address.txt", "r", encoding="utf-8") as log_file:
            print(log_file.read())
    except Exception as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
        return None

if __name__ == "__main__":
    print(Fore.YELLOW + "Get My IP Checker - Version 1.0.0\n" + Style.RESET_ALL)
    ip = get_my_ip()
    if ip is not None:
        log_address(ip)
        print_addresses()
    else:
        print(Fore.RED + "Could not retrieve IP address" + Style.RESET_ALL)
