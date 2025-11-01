import re
import qrcode

def pedir_url():
    # Esto es para validar los caracteres de la URL que estan permitidos
    patron = re.compile(r'^[A-Za-z0-9:/?&=_.\-]+$')

    while True:
        url = input("Ingresa el URL (25 a 50 caracteres): ").strip()

        # Validar caracteres permitidos
        if not patron.fullmatch(url):
            print("❌ Solo se permiten letras, números y símbolos válidos de URL.")
            continue

        # Validar longitud
        if not (25 <= len(url) <= 50):
            print(f"❌ La longitud debe ser entre 25 y 50 caracteres (actual: {len(url)}).")
            continue

        print("✅ URL válido.")
        return url


def generar_codigoQR(url, Nombre_archivo="Tu_Codigo_QR.png"):
    qr = qrcode.make(url)
    qr.save(Nombre_archivo)
    print(f"✅ Código QR guardado como: {Nombre_archivo}")


if __name__ == "__main__":
    url_valido = pedir_url()
    generar_codigoQR(url_valido)
