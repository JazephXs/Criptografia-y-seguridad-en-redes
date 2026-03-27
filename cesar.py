import sys

def cifrar_cesar(texto, n):
    res = ""
    abc = "abcdefghijklmnopqrstuvwxyz"
    for c in texto.lower():
        if c in abc:
            res += abc[(abc.find(c) + n) % 26]
        else:
            res += c
    return res

if __name__ == "__main__":
    texto = input("Introduce el texto a cifrar: ")
    n = int(input("Introduce el número de desplazamiento: "))
    print(f"\nTexto cifrado: {cifrar_cesar(texto, n)}")
