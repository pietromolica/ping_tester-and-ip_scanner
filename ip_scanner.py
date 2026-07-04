import os
import time
from concurrent.futures import ThreadPoolExecutor
from pythonping import ping

def scansiona_ip(ip):
    try:
        # Fa un ping rapido (1 tentativo, attesa max 0.5 secondi) 
        risposta = ping(ip, count=1, timeout=0.5)
        if risposta.success():
            print(f"[ACTIVE] -> {ip} (It responds to pings.)")
            return ip
    except Exception:
        pass
    return None

def main():
    print("=== IP SCANNER ===")
    
    # 1. Scelta della rete base
    base_rete = input("Enter the first three numbers of the network (e.g., 192.168.0): ").strip()
    if not base_rete:
        base_rete = "192.168.0"
        print("Using default network: 192.168.0.X")
        
    # 2. Scelta del range Minimo
    min_input = input("Enter the START IP (Press ENTER to start at 1): ").strip()
    if not min_input:
        ip_min = 1
    else:
        ip_min = int(min_input)
        
    # 3. Scelta del range Massimo
    max_input = input("Enter the END IP (Press ENTER to end at 254): ").strip()
    if not max_input:
        ip_max = 254
    else:
        ip_max = int(max_input)

    # Controllo di sicurezza se l'utente sbaglia a digitare i numeri
    if ip_min > ip_max:
        print("\n[ERROR] The start IP cannot be greater than the end IP! Resetting to default values ​​(1-254).")
        ip_min, ip_max = 1, 254

    print(f"\n Scan {base_rete}.X (From .{ip_min} to .{ip_max})...")
    print("Please wait...\n")
    
    # Crea la lista personalizzata degli IP in base alla scelta
    lista_ip = [f"{base_rete}.{i}" for i in range(ip_min, ip_max + 1)]
    
    dispositivi_trovati = []
    # I Thread fanno i ping in contemporanea per essere velocissimi
    with ThreadPoolExecutor(max_workers=50) as executor:
        risultati = executor.map(scansiona_ip, lista_ip)
        for r in risultati:
            if r:
                dispositivi_trovati.append(r)
                
    print("\n=== SCAN COMPLETE ===")
    print(f"TOTAL DEVICE FOUND: {len(dispositivi_trovati)}")
    
    input("\nPRESS ENTER TO CLOSE THE SCANNER...")

if __name__ == "__main__":
    main()
