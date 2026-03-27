import sys
import time
from scapy.all import IP, ICMP, send

def enviar_mensaje(mensaje, destino="127.0.0.1"):
    relleno_base = "abcdefghijklmnopqrstuvwxyz01234567" 

    identificador = 1234

    print(f"Enviando datos a {destino} con parámetros de sigilo...")

    for i, caracter in enumerate(mensaje):
        payload = (caracter + relleno_base)[:48]

        pkt = IP(dst=destino)/ICMP(id=identificador, seq=i)/payload

        send(pkt, verbose=False)
        print(f"Packet {i} enviado. ID: {identificador}, Seq: {i}, Data: {caracter}")

        time.sleep(0.1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        enviar_mensaje(sys.argv[1])
    else:
        print("Uso: python3 pingv4.py \"mensaje_cifrado\"")
