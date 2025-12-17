from mac_vendor_lookup import MacLookup
import sys

print("[*] Connecting to IEEE Database...")
print("[*] Downloading latest Vendor list... (This takes 10-30 seconds)")

try:
    # السطر ده هو اللي بينزل القائمة من النت
    MacLookup().update_vendors()
    print("\n[✓] SUCCESS! Database updated.")
    print("[*] Now you can run Eagle-Eye.")
except Exception as e:
    print(f"\n[!] Failed: {e}")
    print("[*] Make sure you are connected to the Internet.")

input("\nPress Enter to exit...")