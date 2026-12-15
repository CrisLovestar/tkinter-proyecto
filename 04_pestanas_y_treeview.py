import tkinter as tk
from tkinter import messagebox, ttk


ventana = tk.Tk()
ventana.title("04 - Notebook y Treeview")
ventana.geometry("520x320")

notebook = ttk.Notebook(ventana)
notebook.pack(fill="both", expand=True, padx=12, pady=12)

pestana_tabla = ttk.Frame(notebook)
notebook.add(pestana_tabla, text="Inventario")

columnas = ("codigo", "componente", "cantidad")
tabla = ttk.Treeview(pestana_tabla, columns=columnas, show="headings", height=8)
tabla.heading("codigo", text="Código")
tabla.heading("componente", text="Componente")
tabla.heading("cantidad", text="Cantidad")

tabla.column("codigo", width=90, anchor="center")
tabla.column("componente", width=260, anchor="w")
tabla.column("cantidad", width=100, anchor="center")

datos_iniciales = [
    ("CMP-01", "Sensor de temperatura", 14),
    ("CMP-02", "Módulo relevador 5V", 8),
    ("CMP-03", "Fuente conmutada 12V", 5),
]
for fila in datos_iniciales:
    tabla.insert("", tk.END, values=fila)

tabla.pack(fill="both", expand=True, padx=8, pady=8)

pestana_alta = ttk.Frame(notebook)
notebook.add(pestana_alta, text="Agregar")

ttk.Label(pestana_alta, text="Código:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
entry_codigo = ttk.Entry(pestana_alta, width=24)
entry_codigo.grid(row=0, column=1, padx=10, pady=10)

ttk.Label(pestana_alta, text="Componente:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
entry_comp = ttk.Entry(pestana_alta, width=24)
entry_comp.grid(row=1, column=1, padx=10, pady=10)

ttk.Label(pestana_alta, text="Cantidad:").grid(row=2, column=0, padx=10, pady=10, sticky="e")
entry_cant = ttk.Entry(pestana_alta, width=24)
entry_cant.grid(row=2, column=1, padx=10, pady=10)


def agregar_registro():
    cod = entry_codigo.get().strip()
    comp = entry_comp.get().strip()
    cant_texto = entry_cant.get().strip()

    if not cod or not comp or not cant_texto.isdigit():
        messagebox.showwarning(
            "Datos inválidos",
            "Completa código, componente y una cantidad entera válida.",
        )
        return

    tabla.insert("", tk.END, values=(cod, comp, int(cant_texto)))
    entry_codigo.delete(0, tk.END)
    entry_comp.delete(0, tk.END)
    entry_cant.delete(0, tk.END)
    notebook.select(pestana_tabla)


ttk.Button(pestana_alta, text="Guardar en tabla", command=agregar_registro).grid(
    row=3, column=0, columnspan=2, pady=14
)

ventana.mainloop()
