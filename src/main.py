import flet as ft
import string
import random
ALFABETO = string.ascii__uppercase
clave_simetrica_default = "QWERTYUIOPASDFGHJKLZXCVBNM"
def cifrar_cesar(texto, clave):
    resultado = ""
    for char in texto:
        if char in string.ascii_letters:
            desplazamiento = ord(clave.lower()) - ord('a')
            if char.islower():
                resultado += chr((ord(char) - ord('a') + desplazamiento) % 26 + ord('a'))
            else:
                resultado += chr((ord(char) - ord('A') + desplazamiento) % 26 + ord('A'))
        else:
            resultado += char
    return resultado
def descifrar_cesar(texto, clave):
    return cifrar_cesar(texto,-clave)
    # Cifrado Simetrico:
def cifrar_sustitucion(texto, clave_sustitucion):
        mapeo = str.maketrans(ALFABETO, clave_sustitucion),
        return texto.upper().translate(mapeo)
def descifrar_sustitucion(texto, clave_sustitucion):
        mapeo = str.maketrans(clave_sustitucion, ALFABETO)
        return texto.upper().translate(mapeo)
def generar_claves_asimetricas():
    clave_publica = random.randint(1,100)
    clave_privada = 13
    return clave_publica, clave_privada
def cifrar_asimetrico(texto, clave_publica):
    return cifrar_cesar(texto, clave_publica)
def desifrar_asimetrico(texto, clave_publica, clave_privada):
    clave_inversa= -clave_publica_usada
    return cifrar_cesar(texto, clave_inversa)
def main(page: ft.Page):
    page.title = " Mini juego de Cifrado"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.width = 600
    page.height = 700
    public_key, private_key = generar_claves_asimetricas()
    on.click public_key, private_key
        public_key, private_key = generar_claves_asimetricas()
            clave_publica_display.value = f"Clave Publiva (Desp.): {public_key}"
    clave_privada_display.value = f"Clave Pribada (Secreto):{private_key}"
    page.update()
    def procesar_cifrado(e):
    texto = txt_entrada.value
    if not texto:
            txt_salida.value = "Introduce un texto"
            page.update()
    return
        cifrado_elegido = dd_cifrado.value
        resultado = ""
    clave_usada = ""
            try:
                if cifrado_elegido == "cesar_cifrar":
                    clave = int(txt_clave_cesar.value)
                    resultado = cifrar_cesar(texto, clave)
                    clave_usada = f"Clave de desplazamiento: {clave}"
                    accion = "Cifrado Cesar"
                elif cifrado_elegido == "cesar_descifrar":
                    clave = int(txt_clave_cesar.value)
                    resultado = descrifrar_cesar(texto, clave)
                    clave_usada = f"Clave de desplazamiento: {clave}"
                    accion = "Descifrado Cesar"
                elif cifrado_elegido == "simetrico_cifrar":
                    clave = clave_simetrica_default
                    resultado = cifrar_sustitucion(texto, clave)
                    clave_usada = f"Clave de Sustitución: {clave[:51]}"
                    accion = "Cifrado Simétrico"
                elif cifrado_elegido == "simetrico_descrifrar":
                    clave = clave_simetrica_default
                    resultado = descifrar_sustitucion(texto, clave)
                    clave_usada = f"Clave de Sustitución: {clave[:51]}"
                    accion = "Descifrado Simétrico"
                elif cifrado_elegido == "asimetrico_cifrar":
                    resultado = cifrar_asimetrico(texto, clave_publica)
                    clave_usada = f"Clave Publica Usada: {public_key}"
                    accion = "Cifrado Asimétrico (con clave pública)"
                elif cifrado_elegido == "asimetrico_descifrar":
                    resultado = descifrar_asimetrico(texto, public_key, private_key)
                    clave_usada = f"Clave Privada Usada: {private_key}"
                    accion = "Descifrado Asimétrico (con clave privada)"
                else:
                    txt_salida.value = "Seleccione un método de cifrado/descifrado válido."
                    page.update()
                    return
                txt_salida.value =(
                    f"--- {accion} ---\n"
                    f"Texto Original: {txt_entrada.value}\n"
                    f"Clave Utilizada: {clave_usada}\n"
                    f"Resultado: {resultado}"
                )
            except ValueError:
                txt_salida.value = "Error: La clave debe ser un numero entero."
            except Exception as ex:
                txt_salida.value = f"Ocurrió un error: {ex}"
            page.update()
        txt_entrada = ft.TextField(
            label="Texto a Procesar",
            hint_text="Escribe tu mensaje aquí",
            multiline=True,
            min_lines=2
        )
        dd_cifrado = ft.Dropdownn(
            label = "Selecciona el metodo de cifrado",
            options=[
                ft.dropdown.option("cesar_cifrar", "1. Cifrar (cesar)"),
                ft.dropdown.option("cesar_descifrar", "1. Descifrar (Cesar)"),
                ft.dropdown.option("simetrico_cifrar", "2. Cifrar (Simetrico)"),
                ft.dropdown.option("simetrico_descrifrar", "2. Descifrar (Simetrico)"),
                ft.dopdown.option("asimetrico_cifrar", "3. Cifrar (Asimetrico - Clave Publica)"),
                ft.dropdown.option("asimetrico_descifrar", "3. Descifrar (Asimetrico - Clave Privada)"),
            ],
                value="cesar_cifrar"
        )
        txt_clave_cesar = fr.TextField(
            label="Clave Cesar/Desplazamiento",
            value="3",
            width=250,
            visible=True
        )
        clave_publica_display = ft.Text(f"Clave Publica (Desp.): {public_key}")
        clave_privada_display = ft.Text(f"Clave Privada (Secreta): {private_key}")
        btn_generar_claves = ft.ElevatedButton(
            text="Generar claves Asimetricas",
            on_click=actualizar_claves_asim,
            icon=ft.icons.REFRESH
            )
        btn_procesar = ft.ElevateButton(
        text="Procesar Mensaje",
        on_click=procesar_cifrado,
        icon=ft.icons.LOCK_OPEN
        )
        txt_salida= ft.Text("Resultado: Esperando entrada...", selectable=True)
        claves_asimetricas_container = ft.Column(
            [
                ft.Text("3. Claves Asimetricas (Simulación):", weight=ft.FontWeight.BOLD),
                clave_publica_display,
                clave_privada_display,
                btn_generar_claves,
                ft.Divider()
            ]
        )
        page.add(
            ft.Text("Mini Juego de Cifrado", size=24, weight=ft.FontWeight.BOLD),
            claves_asimetricas_container,
            txt_entrada,
            ft.Row(
                [
                    dd_cifrado,
                    txt_clave_cesar,
                ],
                alignment=ft.MainAxisAlignment.START
            ),
            btn_procesar,
            ft.Container(
                content=ft.Column([txt_salida]),
                padding=15,
                bgcolor=ft.colors.BlueGrey_100,
                border_radius=5,
                width=550
            )
        )
    if __name__ == "__main__":
        ft.app(target=main)