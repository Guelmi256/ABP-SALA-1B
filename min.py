import flet as ft
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.serialization import load_pem_private_key, load_pem_public_key

# --- Lógica de cifrado y descifrado ---

# Cifrado César
def cifrado_cesar(texto, clave):
    resultado = ""
    for caracter in texto:
        if 'a' <= caracter <= 'z':
            resultado += chr((ord(caracter) - ord('a') + clave) % 26 + ord('a'))
        elif 'A' <= caracter <= 'Z':
            resultado += chr((ord(caracter) - ord('A') + clave) % 26 + ord('A'))
        else:
            resultado += caracter
    return resultado

def descifrado_cesar(texto, clave):
    return cifrado_cesar(texto, -clave)

# Cifrado simétrico (Fernet)
def generar_clave_simetrica():
    return Fernet.generate_key()

def cifrado_simetrico(texto, clave):
    f = Fernet(clave)
    return f.encrypt(texto.encode())

def descifrado_simetrico(texto_cifrado, clave):
    f = Fernet(clave)
    return f.decrypt(texto_cifrado).decode()

# Cifrado asimétrico (RSA)
def generar_claves_asimetricas():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()
    return private_key, public_key

def cifrado_asimetrico(texto, clave_publica):
    texto_bytes = texto.encode('utf-8')
    texto_cifrado = clave_publica.encrypt(
        texto_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return texto_cifrado

def descifrado_asimetrico(texto_cifrado, clave_privada):
    texto_descifrado_bytes = clave_privada.decrypt(
        texto_cifrado,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return texto_descifrado_bytes.decode('utf-8')

# --- Interfaz de usuario con Flet ---
def main(page: ft.Page):
    page.title = "Cifrador/Descifrador"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # Variables de estado
    clave_simetrica = generar_clave_simetrica()
    clave_privada_rsa, clave_publica_rsa = generar_claves_asimetricas()
    texto_cifrado_guardado = None

    # Controles de la interfaz
    entrada_texto = ft.TextField(label="Introduce el texto", multiline=True)
    salida_texto = ft.TextField(label="Resultado", read_only=True, multiline=True)
    clave_cesar_input = ft.TextField(label="Clave (César)", keyboard_type=ft.KeyboardType.NUMBER)

    metodo_cifrado_opciones = ft.RadioGroup(
        content=ft.Row([
            ft.Radio(value="cesar", label="Cifrado César"),
            ft.Radio(value="simetrico", label="Cifrado Simétrico"),
            ft.Radio(value="asimetrico", label="Cifrado Asimétrico")
        ])
    )

    # Funciones de los botones
    def cifrar_click(e):
        nonlocal texto_cifrado_guardado
        metodo = metodo_cifrado_opciones.value
        texto = entrada_texto.value

        if not texto:
            salida_texto.value = "Introduce un texto para cifrar."
            page.update()
            return

        if metodo == "cesar":
            try:
                clave = int(clave_cesar_input.value)
                salida_texto.value = cifrado_cesar(texto, clave)
                texto_cifrado_guardado = salida_texto.value
            except ValueError:
                salida_texto.value = "La clave César debe ser un número."
        elif metodo == "simetrico":
            texto_cifrado_guardado = cifrado_simetrico(texto, clave_simetrica)
            salida_texto.value = texto_cifrado_guardado.hex()
        elif metodo == "asimetrico":
            texto_cifrado_guardado = cifrado_asimetrico(texto, clave_publica_rsa)
            salida_texto.value = texto_cifrado_guardado.hex()
        
        page.update()

    def descifrar_click(e):
        metodo = metodo_cifrado_opciones.value
        texto_cifrado = entrada_texto.value

        if not texto_cifrado_guardado:
            salida_texto.value = "Cifra un texto primero."
            page.update()
            return
            
        try:
            if metodo == "cesar":
                clave = int(clave_cesar_input.value)
                salida_texto.value = descifrado_cesar(texto_cifrado, clave)
            elif metodo == "simetrico":
                salida_texto.value = descifrado_simetrico(texto_cifrado_guardado, clave_simetrica)
            elif metodo == "asimetrico":
                salida_texto.value = descifrado_asimetrico(texto_cifrado_guardado, clave_privada_rsa)
            
            page.update()
        except Exception as ex:
            salida_texto.value = f"Error al descifrar: {ex}"
            page.update()

    # Diseño de la página
    page.add(
        ft.Column(
            [
                ft.Text("Aplicación de Cifrado y Descifrado", size=24, weight="bold"),
                ft.Row(
                    [
                        metodo_cifrado_opciones,
                        clave_cesar_input,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                entrada_texto,
                ft.Row(
                    [
                        ft.ElevatedButton("Cifrar", on_click=cifrar_click),
                        ft.ElevatedButton("Descifrar", on_click=descifrar_click),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                salida_texto,
            ]
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
