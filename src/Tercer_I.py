import flet as ft
import string
import random

# --- Lógica de Cifrado (Núcleo del Juego) ---

ALFABETO = string.ascii_uppercase
CLAVE_SIMETRICA_DEFAULT = "QWERTYUIOPASDFGHJKLZXCVBNM" 

# Cifrado César
def cifrar_cesar(texto, clave):
    resultado = ""
    clave = clave % 26
    for caracter in texto.upper():
        if caracter in string.ascii_uppercase:
            indice = string.ascii_uppercase.find(caracter)
            nuevo_indice = (indice + clave) % 26
            resultado += string.ascii_uppercase[nuevo_indice]
        else:
            resultado += caracter
    return resultado

def descifrar_cesar(texto, clave):
    return cifrar_cesar(texto, -clave)

# Cifrado Simétrico (Sustitución Simple)
def cifrar_sustitucion(texto, clave_sustitucion):
    mapeo = str.maketrans(ALFABETO, clave_sustitucion)
    return texto.upper().translate(mapeo)

def descifrar_sustitucion(texto, clave_sustitucion):
    mapeo = str.maketrans(clave_sustitucion, ALFABETO)
    return texto.upper().translate(mapeo)

# Cifrado Asimétrico (Concepto Simulado)
def generar_claves_asimetricas():
    clave_publica = random.randint(3, 8)  # Desplazamiento fácil de comunicar
    clave_privada = 13  # Secreto fijo para el juego
    return clave_publica, clave_privada

def cifrar_asimetrico(texto, clave_publica):
    return cifrar_cesar(texto, clave_publica)

def descifrar_asimetrico(texto, clave_publica_usada, clave_privada):
    # En la simulación, la clave privada autoriza, pero la operación descifra.
    clave_inversa = -clave_publica_usada 
    return cifrar_cesar(texto, clave_inversa)

# --- Interfaz Flet del Mini-Juego ---

def main(page: ft.Page):
    page.title = "Mini-Juego: Desafío de Cifrado 🕵️"
    page.theme_mode = ft.ThemeMode.DARK  # Ambiente más de "hacker"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.padding = 25
    page.window_width = 750
    page.window_height = 800
    public_key, private_key = generar_claves_asimetricas()

    def actualizar_claves_asim(e):
        nonlocal public_key, private_key
        public_key, private_key = generar_claves_asimetricas()
        clave_publica_display.value = f"🔑 PÚBLICA (Desplazamiento): {public_key}"
        clave_privada_display.value = f"🔐 PRIVADA (Código Secreto): {private_key}"
        page.update()

    def procesar_cifrado(e):
        texto = txt_entrada.value
        if not texto:
            txt_salida.value = "🚨 Alerta: Ingresa el mensaje secreto."
            page.update()
            return

        cifrado_elegido = dd_cifrado.value
        resultado = ""
        clave_usada = ""
        accion = ""
        
        try:
            clave_cesar_val = int(txt_clave_cesar.value)
        except ValueError:
            clave_cesar_val = 0
            txt_salida.value = "Error: La clave debe ser un número entero."
            page.update()
            return

        # Lógica de procesamiento
        if cifrado_elegido == "cesar_cifrar":
            resultado = cifrar_cesar(texto, clave_cesar_val)
            clave_usada = f"Desplazamiento: {clave_cesar_val}"
            accion = "ENCRIPTAR CÉSAR"
        
        elif cifrado_elegido == "cesar_descifrar":
            resultado = descifrar_cesar(texto, clave_cesar_val)
            clave_usada = f"Desplazamiento: {clave_cesar_val}"
            accion = "DESENCRIPTAR CÉSAR"

        elif cifrado_elegido == "simetrico_cifrar":
            resultado = cifrar_sustitucion(texto, CLAVE_SIMETRICA_DEFAULT)
            clave_usada = f"CLAVE COMPARTIDA: {CLAVE_SIMETRICA_DEFAULT[:10]}..."
            accion = "ENCRIPTAR SIMÉTRICO"
        
        elif cifrado_elegido == "simetrico_descifrar":
            resultado = descifrar_sustitucion(texto, CLAVE_SIMETRICA_DEFAULT)
            clave_usada = f"CLAVE COMPARTIDA: {CLAVE_SIMETRICA_DEFAULT[:10]}..."
            accion = "DESENCRIPTAR SIMÉTRICO"

        elif cifrado_elegido == "asimetrico_cifrar":
            resultado = cifrar_asimetrico(texto, public_key)
            clave_usada = f"Clave Pública: {public_key}"
            accion = "ENCRIPTAR ASIMÉTRICO (Pública)"
        
        elif cifrado_elegido == "asimetrico_descifrar":
            resultado = descifrar_asimetrico(texto, public_key, private_key)
            clave_usada = f"Clave Privada: {private_key}"
            accion = "DESENCRIPTAR ASIMÉTRICO (Privada)"

        # Mostrar resultado con formato de juego
        txt_salida.value = (
            f"--- [OPERACIÓN: {accion}] ---\n"
            f"TEXTO BASE: {txt_entrada.value}\n"
            f"CLAVE USADA: {clave_usada}\n"
            f"RESULTADO: {resultado}"
        )

        page.update()


    # --- Componentes de la Interfaz ---
    
    # 🕵️ Encabezado del Juego
    encabezado = ft.Container(
        content=ft.Text("Desafío Criptográfico: Proyecto Cifrado", 
        size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400),
        alignment=ft.alignment.center,
        padding=ft.padding.only(bottom=20)
    )

    txt_entrada = ft.TextField(
        label="Mensaje Secreto (Solo letras A-Z)",
        hint_text="Ingresa el código o el texto a cifrar...",
        multiline=True,
        min_lines=2,
        border_radius=10,
        bgcolor=ft.Colors.BLUE_GREY_900
    )

    # 🔑 Selector de Operación
    dd_cifrado = ft.Dropdown(
        label="Protocolo de Cifrado / Operación",
        options=[
            ft.dropdown.Option("cesar_cifrar", "1. CESAR - Cifrar"),
            ft.dropdown.Option("cesar_descifrar", "1. CESAR - Descifrar"),
            ft.dropdown.Option("simetrico_cifrar", "2. SIMÉTRICO - Cifrar"),
            ft.dropdown.Option("simetrico_descifrar", "2. SIMÉTRICO - Descifrar"),
            ft.dropdown.Option("asimetrico_cifrar", "3. ASIMÉTRICO - Cifrar (Clave Pública)"),
            ft.dropdown.Option("asimetrico_descifrar", "3. ASIMÉTRICO - Descifrar (Clave Privada)")
        ],
        value="cesar_cifrar",
        width=350
    )

    # 🗝️ Campo de Clave César
    txt_clave_cesar = ft.TextField(
        label="Clave (César o Numérica)",
        value="3",
        width=250,
        keyboard_type=ft.KeyboardType.NUMBER
    )
    
    btn_procesar = ft.ElevatedButton(
        text="EJECUTAR PROTOCOLO",
        on_click=procesar_cifrado,
        icon=ft.Icons.COMPARE_ARROWS,
        bgcolor=ft.Colors.CYAN_700
    )

    # 3️⃣ Bloque Asimétrico
    clave_publica_display = ft.Text(f"🔑 PÚBLICA (Desplazamiento): {public_key}", color=ft.Colors.LIME_700)
    clave_privada_display = ft.Text(f"🔐 PRIVADA (Código Secreto): {private_key}", color=ft.Colors.RED_100)
    btn_generar_claves = ft.ElevatedButton(
        text="Reiniciar Claves Asimétricas",
        on_click=actualizar_claves_asim,
        icon=ft.Icons.REFRESH
    )
    
    claves_asimetricas_container = ft.Column(
        [
            ft.Text("--- [Sistema Asimétrico] ---", weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_500),
            clave_publica_display,
            clave_privada_display,
            btn_generar_claves,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.START
    )

    # 📄 Salida
    txt_salida = ft.Text(
        "RESULTADO: Esperando instrucción...", 
        selectable=True, 
        font_family="monospace", 
        color=ft.Colors.LIME_700
    )

    salida_container = ft.Container(
        content=ft.Column([txt_salida]),
        padding=15,
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=10,
        width=650,
        margin=ft.margin.only(top=20)
    )

    # Añadir todos los componentes a la página
    page.add(
        encabezado,
        txt_entrada,
        ft.Row(
            [dd_cifrado, txt_clave_cesar],
            alignment=ft.MainAxisAlignment.START,
            spacing=30
        ),
        btn_procesar,
        ft.Divider(height=30),
        claves_asimetricas_container,
        salida_container
    )

# Ejecutar la aplicación Flet
if __name__ == "__main__":
    ft.app(target=main)