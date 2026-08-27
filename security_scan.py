import json

SENSITIVE_IDENTIFIER = "client_secret"

def run_security_scan():
    print("[*] Starting security scan...")
    
    # Mock data to simulate API response check
    sample_response = '{"status": "success", "app_id": "APP-12345"}'
    
    try:
        data = json.loads(sample_response)
        
        if SENSITIVE_IDENTIFIER in data:
            print(f"[-] Security Status: FAIL! Leaked {SENSITIVE_IDENTIFIER}: {data[SENSITIVE_IDENTIFIER]}")
        else:
            print("[+] Security Status: PASS (No sensitive identifier leaked)")
            
    except ValueError:
        print("[-] Error: Response was not valid JSON.")

if __name__ == "__main__":
    run_security_scan()

