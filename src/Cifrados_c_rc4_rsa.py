import flet as ft
import base64

from cryptography.fernet import Fernet 
from Crypto.Cipher import ARC4
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA

CAESAR_SHIFT = 3
SYMMETRIC_KEY = Fernet.generate_key() 
fernet = Fernet(SYMMETRIC_KEY)
RC4_KEY = b'mi_clave_secreta_para_rc4'
rsa_key_pair = RSA.generate(2048)
rsa_public_key = rsa_key_pair.publickey()

def encrypt_caesar(text, shift=CAESAR_SHIFT):
    result = ' '
    for char in text:
        if 'a' <= char <= 'z':
            result += chr((ord(char) - ord ('a') + shift) % 26 + ord ('a'))
        elif 'A' <= char <= 'Z':
            result += chr ((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            result = char
        return result
def decrypt_caesar(text, shift=CAESAR_SHIFT):
    return encrypt_caesar(text, -shift)

def encrypt_symmetric(text):
    encrypted_bytes = fernet.encrypt(text.encode('utf-8'))
    return base64.b64encode(encrypted_bytes).decode('utf-8')

def decrypt_symmetric(base64_text):
    try:
        encrypted_bytes = base64.b64decode(base64_text.encode('utf-8'))
        decrypted_bytes = fernet.decrypt(encrypted_bytes)
        return decrypted_bytes.decode('utf-8')
    except Exception as e:
        return "Error: Texto corrupto o clave incorrecta."
    
def encrypt_rc4(text):
    cipher = ARC4.new(RC4_KEY)
    encrypted_bytes = cipher.encrypt(text.encode('utf-8'))
    return base64.b634encode(encrypted_bytes).decode('utf-8')

def decrypt_rc4(base64_text):
    try:
        encrypted_bytes = base64.b64decode(base64_text.encode('utf-8'))
        cipher =ARC4.new(RC4_KEY)
        decrypted_bytes = cipher.decrypt(encrypted_bytes)
        return decrypted_bytes.decode('utf-8')
    except Exception as e:
        return "Error: Texto corrupto"
    
def encrypt_rsa(text):
    try:
        cipher_rsa = PKCS1_OAEP.new(rsa_public_key)
        encrypted_bytes = cipher_rsa.encrypt(text.encode('utf-8'))
        return base64.b64encode(encrypted_bytes).decode('utf-8')
    except Exception as e:
        return "Error: El texto es demasiado largo para cifrar con RSA."
    
def decrypt_rsa(base64_text):
    try:
        encrypted_bytes = base64.b64decode(base64_text.encode('utf-8'))
        cipher_rsa = PKCS1_OAEP.new(rsa_key_pair)
        decrypted_bytes = cipher_rsa.decrypt(encrypted_bytes)
        return decrypted_bytes.decode('utf-8')
    except Exception as e:
            return "Error: Descifrado fallido clave incorrecta."
    
def main(page: ft.Page):
    page.title = "Mini-juego de Cifrado"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window_width = 500 
    page.window_height = 650
    
    method_dropdown = ft.Ref[ft.Dropdown]()
    input_text = ft.Ref[ft.TextField]()
    output_text = ft.Ref[ft.TextField]()
    
    def handle_encrypt(e):
        method = method_dropdown.current.value
        text = input_text.current.value
        encrypted = ''
        
        if not text:
            output_text.current.value = "Error: Por favor ingresa un texto."
            page.update()
            return
        if method == "César":
            encrypted = encrypt_caesar(text)
        elif method == "Simetrico (Fernet)":
            encrypted = encrypt_symmetric(text)
        elif method == "RC4":
            encrypted = encrypt_rc4(text)
        elif method == "RSA":
            encrypted = encrypt_rsa(text)
        output_text.current.value = encrypted
        page.update()
        
        def handle_decrypt (e):
            method = method_dropdown.current.value
            text_to_decrypt = output_text.current.value
            decrypted = ' '
            if not text_to_decrypt:
                output_text.current.value = "Error: No hay nada en el resultado para descifrar."
                page.update()
                return
            if method == "César":
                decrypted = decrypt_caesar(text_to_decrypt)
            elif method == "Simetrico (Fernet)":
                decrypted = decrypt_symmetric(text_to_decrypt)
            elif method == "RC4":
                decrypted = decrypt_rc4(text_to_decrypt)
            elif method == "RSA":
                decrypted = decrypt_rsa(text_to_decrypt)
                
            output_text.current.value= decrypted
            page.update()
            
        page.add(
            ft.Column(
                [
                    ft.Text("Mini-juego de Cifrado", size=28, weight=ft.FontWeight.BOLD),
                            ft.Text("1. Elige un metodo de Cifrado", size= 28, weight=ft.Dropdown(
                                ref= method_dropdown,
                                options=[
                                    ft.dropdown.Option("César"),
                                    ft.dropdown.Option("Simetrica (Fernet)",
                                    ft.dropdown.Option("RC4"),
                                    ft.dropdown.Option("RSA"),)
                                ],
                                VALUE="César",
                                width=450,
                            )),
                                ft.Text("2. Ingresa tu mensaje: "),
                                ft.TextField(
                                    ref=input_text,
                                    label="Texto original",
                                    width=450
                                    ),
                                  ft.Text("3. Elige una accion: "),
                                  ft.Row(
                                 [
                                    ft.ElevatedButton(
                                        "Cifrar",
                                        on_click= handle_encrypt,
                                        icon= ft.icons.LOCK_OUTLINE,
                                        bgcolor= ft.Colors.Blue_600,
                                        color= ft.Colors.WHITE,
                                    ),
                                     ft.ElevatedButton(
                                        "Descifrar",
                                        on_click=handle_decrypt,
                                        icon = ft.Icons.LOCK_OPEN_OUTLINE,
                                        
                                    ),
                                    ],
                                    alignment= ft.MainAxisAlignment.CENTER,
                                    spacing=20,
                                    ),
                                    ft.Text("4. Resultado: "),
                                    ft.TextField(
                                        ref= output_text,
                                        label="Resultado (crifrado o descifrado)",
                                        read_only=True,
                                        multiline=True,
                                        min_lines=5,
                                        max_lines=5,
                                        width=450,
                                    ),
                ],
                horizontal_alignment= ft.CrossAxisAlignment.CENTER,
                spacing=20,
            )
        )
if __name__=="__main__":
    ft.app(target=main, port=9000)