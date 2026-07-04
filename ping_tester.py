import os
import time
from datetime import datetime
from pythonping import ping

def controlla_connessione():
    print("=== PING TESTER ===") 
    ip_bersaglio = input("IP: ").strip()
    
    if not ip_bersaglio:
        ip_bersaglio = "8.8.8.8"
        print("IP not found. Test monitoring on: 8.8.8.8")
    
    print(f"\n[INFO] Test monitoring on {ip_bersaglio}...")
    print("Press CTRL+C to stop the program.\n")
    
    while True:
        try:
            risposta = ping(ip_bersaglio, count=2, timeout=1)
            ora_attuale = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            if risposta.success():
                print(f"[{ora_attuale}] LINE OK - Average latency: {risposta.rtt_avg_ms} ms")
            else:
                # Scrive l'errore SOLO a schermo
                print(f"[{ora_attuale}] !!! WARNING: CONNECTION LOST or IP UNREACHABLE !!!")
                
                # Fa il Beep acustico
                if os.name == 'nt':
                    import winsound
                    winsound.Beep(1000, 500)
                else:
                    print('\a')
                    
            time.sleep(2)
            
        except KeyboardInterrupt:
            print("\n[INFO] Monitoring stopped by you.")
            input("\nPress ENTER to permanently close the window....")
            break
        except Exception as e:
            # Se c'è un qualsiasi altro errore di sistema, lo scrive a schermo e non crasha
            print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] [ERRORE] An issue has occurred: {e}")
            time.sleep(5)

if __name__ == "__main__":
    controlla_connessione()

