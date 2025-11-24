import requests
import urllib.parse
import sys

def scan_xss(url):
    payload = "<script>alert(1)</script>"
    test_url = url + urllib.parse.quote(payload)

    try:
        r = requests.get(test_url, timeout=5)
    except:
        print("[!] Could not connect.")
        return

    if payload in r.text:
        print("[+] Possible XSS vulnerability found!")
        print("Payload reflected successfully.")
    else:
        print("[-] No reflected XSS found.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <url>")
        sys.exit()

    scan_xss(sys.argv[1])
