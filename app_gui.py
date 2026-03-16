# Importamos la librería Tkinter
import tkinter as tk

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Gestor de Datos - Aplicación GUI")
ventana.geometry("400x350")

# -----------------------------
# FUNCIONES
# -----------------------------

def agregar_dato():
    """
    Esta función agrega el texto ingresado en el campo
    a la lista de datos (Listbox).
    """
    dato = campo_texto.get()

    # Verificamos que el campo no esté vacío
    if dato != "":
        lista_datos.insert(tk.END, dato)
        campo_texto.delete(0, tk.END)


def limpiar_datos():
    """
    Esta función elimina todos los elementos
    de la lista de datos.
    """
    lista_datos.delete(0, tk.END)


# -----------------------------
# COMPONENTES DE LA INTERFAZ
# -----------------------------

# Etiqueta de título
label_titulo = tk.Label(ventana, text="Ingreso de Datos", font=("Arial", 14))
label_titulo.pack(pady=10)

# Etiqueta para el campo de texto
label_ingreso = tk.Label(ventana, text="Ingrese información:")
label_ingreso.pack()

# Campo de texto
campo_texto = tk.Entry(ventana, width=30)
campo_texto.pack(pady=5)

# Botón agregar
boton_agregar = tk.Button(
    ventana,
    text="Agregar",
    command=agregar_dato
)
boton_agregar.pack(pady=5)

# Lista donde se mostrarán los datos
lista_datos = tk.Listbox(ventana, width=40, height=10)
lista_datos.pack(pady=10)

# Botón limpiar
boton_limpiar = tk.Button(
    ventana,
    text="Limpiar Lista",
    command=limpiar_datos
)
boton_limpiar.pack(pady=5)

# Ejecutar la aplicación
ventana.mainloop()