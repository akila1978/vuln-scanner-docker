import nmap
import sys

def run_vulnerability_scan(target):
    nm = nmap.PortScanner()
    print(f"--- Scanning Target: {target} ---")
    
    # Nmap Vulnerability Scan (Takes a few minutes)
    nm.scan(target, arguments='-v -sV -T4 -Pn --script vuln')
    
    for host in nm.all_hosts():
        print(f"\n[+] Host Found: {host} ({nm[host].hostname()})")
        print(f"[+] Status: {nm[host].state()}")
        
        for proto in nm[host].all_protocols():
            print(f"\n--- Protocol: {proto} ---")
            ports = nm[host][proto].keys()
            for port in ports:
                state = nm[host][proto][port]['state']
                service = nm[host][proto][port]['name']
                product = nm[host][proto][port]['product']
                version = nm[host][proto][port]['version']
                
                print(f"\nPORT {port}: {state} | SERVICE: {service} (v{product} {version})")
                
                if 'script' in nm[host][proto][port]:
                    print("  [!] POTENTIAL VULNERABILITIES:")
                    for script_id, result in nm[host][proto][port]['script'].items():
                        print(f"      > {script_id}:\n      {result.strip()}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_vulnerability_scan(sys.argv[1])
    else:
        print("[!] Error: No target IP provided.")