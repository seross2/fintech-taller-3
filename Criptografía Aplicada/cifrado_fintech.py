from cryptography.fernet import Fernet, InvalidToken

# 1. Generar clave maestra
def generar_clave():
    return Fernet.generate_key()

# 2. Función de cifrado
def cifrar_datos(mensaje, clave):
    f = Fernet(clave)
    return f.encrypt(mensaje.encode())

# 3. Función de descifrado
def descifrar_datos(encriptado, clave):
    f = Fernet(clave)
    try:
        return f.decrypt(encriptado).decode()
    except InvalidToken:
        return "Error: Token inválido o clave incorrecta."

# Simulación de uso
mi_clave = generar_clave()
datos_bancarios = input("Ingrese el mensaje o monto a cifrar: ")

print(f"Original: {datos_bancarios}")
token = cifrar_datos(datos_bancarios, mi_clave)
print(f"Cifrado (Fernet): {token}")
print(f"Descifrado: {descifrar_datos(token, mi_clave)}")