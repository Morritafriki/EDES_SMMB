import tkinter as tk
from PIL import Image, ImageTk
import time

# ------------------- LÓGICA -------------------
def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""
    return (celsius * 9/5) + 32

def tabla_multiplicar(numero):
    """Genera la tabla de multiplicar de un número hasta 10."""
    resultado = ""
    for i in range(1, 11):
        # Asegura un formato claro y alineado
        resultado += f"{numero:^3} x {i:<2} = {numero * i:<3}\n"
    return resultado

# ------------------- FUNCIONES DE INTERFAZ -------------------
def limpiar_frames():
    """Oculta todos los frames de contenido para mostrar solo uno."""
    for frame in (menu_frame, conversion_frame, tabla_frame):
        frame.grid_forget()

def mostrar_menu():
    """Muestra el frame principal del menú."""
    limpiar_frames()
    # Centra el frame en la fila 2 de la ventana principal
    menu_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
    titulo_principal.config(text="🌸 Programa Completo Femenino 🌸")

def mostrar_conversion():
    """Muestra el frame para la conversión de temperatura."""
    limpiar_frames()
    conversion_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
    titulo_principal.config(text="🌸 Conversión de temperatura 🌸")
    entry_celsius.delete(0, tk.END) # Limpiar entrada
    resultado_conversion.config(text="") # Limpiar resultado

def mostrar_tabla():
    """Muestra el frame para la tabla de multiplicar."""
    limpiar_frames()
    tabla_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
    titulo_principal.config(text="🌸 Tabla de multiplicar 🌸")
    entry_numero.delete(0, tk.END) # Limpiar entrada
    # Limpiar contenido del widget Text
    resultado_tabla_text.delete(1.0, tk.END)

def actualizar_reloj():
    """Actualiza la etiqueta del reloj cada segundo."""
    hora_actual = time.strftime("%H:%M:%S")
    reloj_label.config(text=hora_actual)
    # Llama a sí misma después de 1000 ms (1 segundo)
    ventana.after(1000, actualizar_reloj)

def crear_boton(frame, texto, comando, row, column, padx=10, pady=10, columnspan=1, sticky="ew"):
    """Función de utilidad para crear y posicionar botones con estilo."""
    btn = tk.Button(frame, text=texto, font=("Comic Sans MS", 12, "bold"),
                    bg="#F8AFCB", fg="white", activebackground="#F78FB3", activeforeground="white",
                    bd=0, relief="flat", padx=10, pady=5, command=comando)
    btn.bind("<Enter>", lambda e: btn.config(bg="#F78FB3"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#F8AFCB"))
    btn.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky, columnspan=columnspan)
    return btn

# ------------------- VENTANA PRINCIPAL -------------------
ventana = tk.Tk()
ventana.title("🌸 Programa Completo 🌸")
ventana.configure(bg="#FDEFF6")
ventana.state("zoomed") # Inicia maximizada

# Configurar que la columna 0 y la fila 2 (donde van los frames de contenido) se expandan
ventana.grid_columnconfigure(0, weight=1)
ventana.grid_rowconfigure(2, weight=1) # La fila donde se colocan los frames de contenido

# --- Elementos Superiores ---

# Logo (Fila 0)
logo_img = None
titulo_row = 0 # Fila de inicio del título si no hay logo

try:
    # Intenta cargar el logo de la ruta
    logo = Image.open("images.png") # ¡Asegúrate de tener este archivo!
    logo = logo.resize((120, 120))
    logo_img = ImageTk.PhotoImage(logo)
    # Colocamos el logo en la fila 0, centrado
    logo_label = tk.Label(ventana, image=logo_img, bg="#FDEFF6")
    logo_label.grid(row=0, column=0, pady=10)
    titulo_row = 1 # Si hay logo, el título y reloj van más abajo
except FileNotFoundError:
    print("No se pudo cargar el logo 'tu_logo.png'. Asegúrate de que el archivo exista en la misma carpeta.")
    
# Título Principal Dinámico
titulo_principal = tk.Label(ventana, text="", font=("Segoe Script", 20, "bold"),
                           bg="#FDEFF6", fg="#F56C9F")
titulo_principal.grid(row=titulo_row, column=0, pady=5)


# ------------------- FRAME DEL MENÚ (Contenido Fila 2) -------------------
menu_frame = tk.Frame(ventana, bg="#FDEFF6", bd=2, relief="groove")
menu_frame.grid_columnconfigure(0, weight=1)

crear_boton(menu_frame, "Conversión de temperatura", mostrar_conversion, 0, 0, padx=50, pady=15).config(width=25)
crear_boton(menu_frame, "Tabla de multiplicar", mostrar_tabla, 1, 0, padx=50, pady=15).config(width=25)
crear_boton(menu_frame, "Salir", ventana.destroy, 2, 0, padx=50, pady=15).config(width=25)

# ------------------- FRAME CONVERSIÓN (Contenido Fila 2) -------------------
conversion_frame = tk.Frame(ventana, bg="#FDEFF6", bd=2, relief="groove")
conversion_frame.grid_columnconfigure(0, weight=1)

# Lógica de conversión
def convertir():
    try:
        celsius = float(entry_celsius.get())
        fahrenheit = celsius_a_fahrenheit(celsius)
        resultado_conversion.config(text=f"{celsius:.2f} °C = {fahrenheit:.2f} °F 💖", fg="#F56C9F")
    except ValueError:
        resultado_conversion.config(text="Por favor, introduce un valor decimal válido ❌", fg="red")

lbl_celsius = tk.Label(conversion_frame, text="Introduce temperatura en °C:", bg="#FDEFF6", font=("Comic Sans MS", 12))
lbl_celsius.grid(row=0, column=0, pady=(20, 5))

entry_celsius = tk.Entry(conversion_frame, font=("Comic Sans MS", 12), justify="center", width=20)
entry_celsius.grid(row=1, column=0, pady=5)

crear_boton(conversion_frame, "Convertir", convertir, 2, 0, pady=10)

resultado_conversion = tk.Label(conversion_frame, text="", bg="#FDEFF6", font=("Comic Sans MS", 14, "bold"))
resultado_conversion.grid(row=3, column=0, pady=15)

# Botón Volver 
crear_boton(conversion_frame, "Volver al menú", mostrar_menu, 4, 0, pady=(20, 10), sticky="")


# ------------------- FRAME TABLA (Contenido Fila 2) -------------------
tabla_frame = tk.Frame(ventana, bg="#FDEFF6", bd=2, relief="groove")
tabla_frame.grid_columnconfigure(0, weight=1)
tabla_frame.grid_rowconfigure(3, weight=1) # El widget de texto debe expandirse

# Lógica de la tabla
def generar_tabla():
    resultado_tabla_text.delete(1.0, tk.END) # Limpiar siempre antes de escribir
    try:
        numero = int(entry_numero.get())
        if numero < 1 or numero > 1000: # Validación adicional
            resultado_tabla_text.insert(tk.END, "Por favor, introduce un número entero razonable (1-1000) 🧐")
            resultado_tabla_text.config(fg="red")
            return

        tabla_generada = tabla_multiplicar(numero)
        resultado_tabla_text.insert(tk.END, tabla_generada)
        resultado_tabla_text.config(fg="#F56C9F")
    except ValueError:
        resultado_tabla_text.insert(tk.END, "Por favor, introduce un número entero válido ❌")
        resultado_tabla_text.config(fg="red")

lbl_numero = tk.Label(tabla_frame, text="Introduce un número entero:", bg="#FDEFF6", font=("Comic Sans MS", 12))
lbl_numero.grid(row=0, column=0, pady=(20, 5))

entry_numero = tk.Entry(tabla_frame, font=("Comic Sans MS", 12), justify="center", width=20)
entry_numero.grid(row=1, column=0, pady=5)

crear_boton(tabla_frame, "Mostrar tabla", generar_tabla, 2, 0, pady=10)

# Frame contenedor para el Text y Scrollbar
text_container = tk.Frame(tabla_frame, bd=1, relief="sunken")
text_container.grid(row=3, column=0, padx=20, pady=(10, 5), sticky="nsew")
text_container.grid_columnconfigure(0, weight=1)
text_container.grid_rowconfigure(0, weight=1)

scrollbar_tabla = tk.Scrollbar(text_container)
scrollbar_tabla.grid(row=0, column=1, sticky="ns")

resultado_tabla_text = tk.Text(text_container, bg="#FFFFFF", font=("Courier", 12),
                               yscrollcommand=scrollbar_tabla.set, wrap="none", height=10)
resultado_tabla_text.grid(row=0, column=0, sticky="nsew")

scrollbar_tabla.config(command=resultado_tabla_text.yview)

# Botón Volver
crear_boton(tabla_frame, "Volver al menú", mostrar_menu, 4, 0, pady=(20, 10))

# ------------------- INICIO -------------------
mostrar_menu()
ventana.mainloop()