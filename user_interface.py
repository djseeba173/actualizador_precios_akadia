import tkinter as tk
from tkinter import filedialog, messagebox
from price_changer import actualizar_precios
import os

print("Iniciando la interfaz de usuario...")

# Crear ventana principal
root = tk.Tk()
root.title("Actualizador de Precios Akadia")
root.geometry("500x300")

# Variables para guardar rutas
ruta_nube = ""
ruta_akadia = ""

def seleccionar_nube():
    global ruta_nube
    ruta_nube = filedialog.askopenfilename(title="Seleccionar Excel de la tienda", filetypes=[("Excel files", "*.xlsx")])
    label_nube.config(text=os.path.basename(ruta_nube))

def seleccionar_akadia():
    global ruta_akadia
    ruta_akadia = filedialog.askopenfilename(title="Seleccionar lista de precios Akadia", filetypes=[("Excel files", "*.xlsx")])
    label_akadia.config(text=os.path.basename(ruta_akadia))

def ejecutar_actualizacion():
    if not ruta_nube or not ruta_akadia:
        messagebox.showerror("Error", "Seleccioná ambos archivos antes de continuar.")
        return

    base = os.path.dirname(os.path.abspath(__file__))
    resultados = os.path.join(base, "resultados")
    os.makedirs(resultados, exist_ok=True)

    ruta_excel = os.path.join(resultados, "excel_nube_actualizado.xlsx")
    ruta_txt = os.path.join(resultados, "libros_akadia_no_encontrados.txt")

    try:
        col_isbn_nube = int(entry_isbn_nube.get())
        col_precio_nube = int(entry_precio_nube.get())
        col_isbn_akadia = int(entry_isbn_akadia.get())
        col_precio_akadia = int(entry_precio_akadia.get())
        col_editorial_nube = 5  # Por ahora lo dejamos fijo
    except ValueError:
        messagebox.showerror("Error", "Ingresá solo números en los campos de columna.")
        return
    # Parámetros fijos por ahora (después los hacemos elegibles)
    contador, errores = actualizar_precios(
        ruta_nube=ruta_nube,
        ruta_akadia=ruta_akadia,
        col_isbn_nube=col_isbn_nube,
        col_precio_nube=col_precio_nube,
        col_editorial_nube=col_editorial_nube,
        col_isbn_akadia= col_isbn_akadia,
        col_precio_akadia=col_precio_akadia,
        ruta_salida_excel=ruta_excel,
        ruta_salida_txt=ruta_txt
    )

    messagebox.showinfo("Proceso completado", f"Precios actualizados: {contador}\nLibros no encontrados: {errores}")

# Botones y etiquetas
btn_nube = tk.Button(root, text="Seleccionar Excel de la tienda", command=seleccionar_nube)
btn_nube.pack(pady=10)

label_nube = tk.Label(root, text="Ningún archivo seleccionado")
label_nube.pack()

btn_akadia = tk.Button(root, text="Seleccionar lista de precios Akadia", command=seleccionar_akadia)
btn_akadia.pack(pady=10)

label_akadia = tk.Label(root, text="Ningún archivo seleccionado")
label_akadia.pack()


# Campos para ingresar columnas
frame_campos = tk.Frame(root)
frame_campos.pack(pady=10)

tk.Label(frame_campos, text="Columna ISBN (tienda):").grid(row=0, column=0, sticky="e")
entry_isbn_nube = tk.Entry(frame_campos, width=5)
entry_isbn_nube.grid(row=0, column=1)

tk.Label(frame_campos, text="Columna Precio (tienda):").grid(row=1, column=0, sticky="e")
entry_precio_nube = tk.Entry(frame_campos, width=5)
entry_precio_nube.grid(row=1, column=1)

tk.Label(frame_campos, text="Columna ISBN (Akadia):").grid(row=2, column=0, sticky="e")
entry_isbn_akadia = tk.Entry(frame_campos, width=5)
entry_isbn_akadia.grid(row=2, column=1)

tk.Label(frame_campos, text="Columna Precio (Akadia):").grid(row=3, column=0, sticky="e")
entry_precio_akadia = tk.Entry(frame_campos, width=5)
entry_precio_akadia.grid(row=3, column=1)

btn_ejecutar = tk.Button(root, text="Actualizar precios", command=ejecutar_actualizacion, bg="green", fg="white")
btn_ejecutar.pack(pady=20)


# Ejecutar ventana
root.mainloop()