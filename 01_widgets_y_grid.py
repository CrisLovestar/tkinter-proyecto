import tkinter as tk


def actualizar_saludo():
    nombre = entrada_nombre.get().strip()
    if nombre:
        etiqueta_resultado.config(text=f"Hola, {nombre}. Listo para trabajar en VS Code.")
    else:
        etiqueta_resultado.config(text="Escribe un nombre primero.")


def limpiar():
    entrada_nombre.delete(0, tk.END)
    etiqueta_resultado.config(text="Esperando entrada...")


ventana = tk.Tk()
ventana.title("01 - Widgets básicos y Grid")
ventana.geometry("420x180")
ventana.resizable(False, False)

tk.Label(ventana, text="Nombre:", font=("Segoe UI", 11)).grid(
    row=0, column=0, padx=(16, 8), pady=(20, 8), sticky="e"
)

entrada_nombre = tk.Entry(ventana, font=("Segoe UI", 11), width=26)
entrada_nombre.grid(row=0, column=1, padx=(0, 16), pady=(20, 8), sticky="w")
entrada_nombre.focus()

tk.Button(ventana, text="Saludar", command=actualizar_saludo, width=12).grid(
    row=1, column=0, columnspan=2, pady=6
)

tk.Button(ventana, text="Limpiar", command=limpiar, width=12).grid(
    row=2, column=0, columnspan=2, pady=(0, 10)
)

etiqueta_resultado = tk.Label(
    ventana, text="Esperando entrada...", font=("Segoe UI", 10, "italic")
)
etiqueta_resultado.grid(row=3, column=0, columnspan=2, pady=(4, 12))

ventana.mainloop()
