import pexpect
import sys
import urllib.request
import ssl

VPS_IP = "51.195.40.176"
PASSWORD = "M1WFG1dUraw"
USER = "ubuntu"

def run_ssh_command(cmd):
    ssh_cmd = f'ssh -o StrictHostKeyChecking=no {USER}@{VPS_IP} "{cmd}"'
    child = pexpect.spawn(ssh_cmd)
    
    index = child.expect(['[pP]assword:', pexpect.EOF, pexpect.TIMEOUT], timeout=30)
    if index == 0:
        child.sendline(PASSWORD)
        child.expect(pexpect.EOF, timeout=30)
        output = child.before.decode('utf-8', errors='ignore')
        return output
    elif index == 1:
        output = child.before.decode('utf-8', errors='ignore')
        return output
    else:
        return ""

def verify():
    print("=== STARTING VPS SERVICE HEALTH CHECKS ===")
    nginx_status = run_ssh_command("systemctl is-active nginx").strip()
    php_status = run_ssh_command("systemctl is-active php8.4-fpm").strip()
    print(f"Nginx Service Status: {nginx_status}")
    print(f"PHP 8.4-FPM Service Status: {php_status}")
    
    ctx = ssl.create_default_context()
    
    pages_to_test = [
        "https://sintmaartenmagazine.com/",
        "https://sintmaartenmagazine.com/login",
        "https://sintmaartenmagazine.com/login-create_account=1",
        "https://sintmaartenmagazine.com/login-back=my-account"
    ]
    
    print("\n=== VERIFYING ROUTE CODES OVER HTTPS ===")
    for url in pages_to_test:
        print(f"Querying {url} ...")
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, context=ctx, timeout=10) as response:
                code = response.getcode()
                content = response.read().decode('utf-8', errors='ignore')
                print(f"  -> SUCCESS: HTTP Status {code} (Length: {len(content)} bytes)")
                
                # Check for WhatsApp link presence in home page
                if url == "https://sintmaartenmagazine.com/":
                    if "wa.me/17862174306" in content:
                        print("  -> SUCCESS: Clickable WhatsApp link found in layout!")
                    else:
                        print("  -> WARNING: Clickable WhatsApp link was NOT found in home layout!")
                        
        except Exception as e:
            print(f"  -> FAILED: {e}")

if __name__ == "__main__":
    verify()
