import sys
from scapy.all import rdpcap, ICMP, Raw

def descifrar_cesar(texto, n):
    res = ""
    abc = "abcdefghijklmnopqrstuvwxyz"
    for c in texto.lower():
        if c in abc:
            res += abc[(abc.find(c) - n) % 26]
        else:
            res += c
    return res

def analizar(ruta_pcap):
    try:
        paquetes = rdpcap(ruta_pcap)
        cifrado = ""
        for pkt in paquetes:
            if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:
                if pkt.haslayer(Raw):
                    load = pkt[Raw].load
                    cifrado += chr(load[0])

        if not cifrado:
            print("No se encontraron datos en los paquetes ICMP. Revisa el tamaño del payload.")
            return

        final = "".join([cifrado[i] for i in range(len(cifrado)) if i == 0 or cifrado[i] != cifrado[i-1]])
        print(f"\n{final}\n")

        for i in range(1, 26):
            msg = descifrar_cesar(final, i)
            color = "\033[92m" if i == 9 else ""
            reset = "\033[0m"
            print(f"{color}{i:02d} | {msg} {i}{reset}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        analizar(sys.argv[1])
    else:
        print("Uso: python3 readv2.py archivo.pcapng")
