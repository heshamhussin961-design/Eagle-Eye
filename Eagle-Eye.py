import scapy.all as scapy
import socket
import sys
import requests # هنستخدم دي عشان نسأل السيرفر
import time
from colorama import Fore, Style, init

# ---------------------------------------------------------
# Tool Name: Eagle-Eye v2.0 (ONLINE SNIPER) 🦅🌍
# Author: Cyber Man
# Description: Queries live API for accurate Vendor names
# ---------------------------------------------------------

init(autoreset=True)

def banner():
    print(Fore.RED + Style.BRIGHT + r"""
    ___________________________________________________
    |                                                 |
    |      EAGLE-EYE v2.0 (ONLINE SNIPER) 🦅🌍        |
    |      Fetching live data from MacVendors API     |
    |___________________________________________________|
    """ + Style.RESET_ALL)

def get_vendor_online(mac):
    # السيرفر ده دقيق جداً بس لازم نستنى ثانية بين كل طلب
    url = f"https://api.macvendors.com/{mac}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.text.strip() # جبنا الاسم!
        else:
            return "Unknown/Private" # مش موجود في قاعدة البيانات العالمية
    except:
        return "Connection Error"

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def scan(ip_range):
    print(Fore.YELLOW + f"[*] Target Range: {ip_range}")
    print(Fore.YELLOW + f"[*] Sweeping Network... Please wait.\n")
    
    arp_request = scapy.ARP(pdst=ip_range)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast/arp_request
    
    try:
        answered_list = scapy.srp(arp_request_broadcast, timeout=3, verbose=False)[0]
    except PermissionError:
        print(Fore.RED + "[!] ERROR: Run as Administrator!")
        sys.exit()

    clients_list = []
    print(Fore.CYAN + f"[*] Found {len(answered_list)} devices. Resolving names online...")
    print(Fore.CYAN + "[*] This might take a few seconds per device (to avoid ban)...")
    
    for element in answered_list:
        mac_addr = element[1].hwsrc
        ip_addr = element[1].psrc
        
        # هنجيب الاسم أونلاين
        print(Fore.YELLOW + f"    > Checking: {ip_addr} ...", end="\r")
        vendor_name = get_vendor_online(mac_addr)
        time.sleep(1) # استراحة ثانية عشان السيرفر ميعملش بلوك
        
        client_dict = {
            "ip": ip_addr, 
            "mac": mac_addr,
            "vendor": vendor_name
        }
        clients_list.append(client_dict)
    
    return clients_list

def print_result(results_list):
    print("\n" + Fore.GREEN + "{:<18} {:<20} {:<30}".format("IP Address", "MAC Address", "Vendor"))
    print(Fore.WHITE + "-" * 75)
    
    for client in results_list:
        vendor_color = Fore.WHITE
        if "Unknown" in client["vendor"] or "Private" in client["vendor"]:
            vendor_color = Fore.RED
        else:
            vendor_color = Fore.GREEN # الشركات المعروفة هتنور أخضر
            
        print(f"{Fore.WHITE}{client['ip']:<18} {client['mac']:<20} {vendor_color}{client['vendor']}")
    
    print(Fore.WHITE + "-" * 75)
    print(Fore.CYAN + f"[*] Total Targets Found: {len(results_list)}")

if __name__ == "__main__":
    banner()
    my_ip = get_local_ip()
    target_range = my_ip[:my_ip.rfind('.')] + ".1/24"
    
    try:
        scan_result = scan(target_range)
        print_result(scan_result)
    except Exception as e:
        print(Fore.RED + f"[!] Error: {e}")