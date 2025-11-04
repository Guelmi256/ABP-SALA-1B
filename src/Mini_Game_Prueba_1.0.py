import flet as ft
import os 
from flet.security import encrypt, decrypt 

SYMMETRIC_SECRET_KEY = "mi_clave_secreta_flet_debe_ser_larga"
ASYMMETRIC_PUBLIC_SHIFT = 7
ASYMMETRIC_PRIVATE_SHIFT = 19 

def caesar_cipher(text, shift, mode='encrypt'):
    result = ''
    shift = shift if mode == 'encrypt' else -shift 
    
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shifted_char = chr((ord(char) -start + shift) % 26 + start)
            result += shifted_char
        else:
            result += char 
    return result 

def main(page: ft.Page):
    page.title = "Mini-juego de Cifrado"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.window_width = 500
    page.update()
    
    txt_input = ft.TextField(
        label="Ingresa la frase o palabra",
        multiline=True,
        min_lines=2,
        max_lines=4,
        width=450,
    )
    
    dd_cipher_method = ft.Dropdown(
        label = "Metodo de Caifrado",
        options=[
            ft.dropdown.Option("Caesar", "Cifrado Cesar (Shift=3)"),
            ft.dropdown.Option("symmetric", "Cifrado Simetrico"),
            ft.dropdown.Option("asymmetric", "Crifrado Asimetrico (Simulación)"),
        ],
        value = "caesar",
        width=450,
    )
    
    txt_result = ft.TextField(
        label="Resultado",
        read_only=True,
        multiline=True,
        min_line=2,
        max_lines=4,
        width=450,
    )
    lbl_status = ft.Text("Listo", color=ft.colors.GREEN_700)
    def handle_cipher(e, action):
        input_text = txt_input.value
        method = dd_cipher_method.value
        result = ""
        
        if not input_text:
            lbl_status.value = "Ingresa un texto para cifrar/descifrar"
            lbl_status.color = ft.colors.RED_500
        else:
            try:
                if method == "caesar":
                    shift = 3
                    result = caesar_cipher(input_text, shift, action)
                    lbl_status.value = f"{action.capitalize()}do con Cesar (Shift={shift})"
                    lbl_status.color = ft.colors.GREEN_700
                    
                elif method == "symmetric":
                    if action == 'encrypt':
                        result = encrypt(SYMMETRIC_SECRET_KEY, input_text)
                        lbl_status.value = "Cifrado Simetrico Exitoso"
                        lbl_status.color = ft.colors.GREEN_700
                    else: 
                        result = caesar_cipher(input_text, SYMMETRIC_SECRET_KEY, input_text)
                        lbl_status.value = "Descrifrado Simétrico Exitoso."
                elif method == "asymetric":
                    if action == 'encrypt':
                        result = caesar_cipher(input_text, ASYMMETRIC_PUBLIC_SHIFT, 'encrypt')
                        lbl_status.value= f"(Cifrado Asimetrico (Clave Publica={ASYMMETRIC_PUBLIC_SHIFT})."
                    else:
                        result = caesar_cipher(input_text, ASYMMETRIC_PRIVATE_SHIFT, 'encrypt')
                        lbl_status.value = f"Descifrado Asimetrico (Clave Privada={ASYMMETRIC_PRIVATE_SHIFT})."
            except Exception as ex:
                result = "Error: no se pudo realizar la operación, revisa el texto y la clave."
                lbl_status.value= f"ERROR en {method}: {ex}"
                lbl_status.color = ft.colors.RED_500
                
            txt_result.value = result
            page.update()
def handle_cipher(e, action):
    text="Cifrar",
    icon=ft.icons.LOCK_OPEN,
    on_click=lambda e: handle_cipher(e, 'encrypt'),
btn_encrypt = ft.ElevatedButton(
    text="Cifrar",
    icon=ft.icons.LOCK_OPEN,
    on_click=lambda e: handle_cipher(e, 'encrypt'),
    style=ft.ButtonStyle(bgcolor=ft.colors.BLUE_600, color=ft.colors.WHITE),
    width=200
)
btn_decrypt = ft.ElevatedButton(
    text="Descifrar",
    icon=ft.icons.LOCK,
    on_click= lambda e: handle_cipher(e, 'decrypt'),
    style=ft.ButtonStyle(bgcolor=ft.colors.Purple.600, color=ft.colors.WHITE),
)
    Page.add(
        [
            ft.Text("Selector y Aplicador de Cifrado", style=ft.TextStyle(Size=20, weight=ft.FontWeight.BOLD)),
            ft.Divider(),
            ft.dd_cipher_method
            ft.Text("Texto de entrada/Cifrado:", style=ft.FontWeight.BOLD),
            txt.input,
        ft.Row(
            [btn_encrypt, btn_decrypt],
            alignment=ft.MainAxisAlignment.CENTER
),
            ft.Divider(),
            ft.Text("Resultado:", style=ft.FontWeight.BOLD),
            txt_result,
            lbl_status
)


if __name__ == "__main__":
    os.environ['My_App_Secret_Key'] = SYMMETRIC_SECRET_KEY
    ft.app(target=main)
    