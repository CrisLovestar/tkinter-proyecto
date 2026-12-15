import tkinter as tk
from tkinter import ttk


def enviar_configuracion():
    modo = var_modo.get()
    notificaciones = "Activadas" if var_notif.get() else "Desactivadas"
    nivel = combo_nivel.get()
    reintentos = spin_reintentos.get()

    resumen = (
        f"Modo: {modo} | Notificaciones: {notificaciones}\n"
        f"Nivel: {nivel} | Reintentos: {reintentos}"
    )
    lbl_resumen.config(text=resumen)


ventana = tk.Tk()
ventana.title("02 - Controles de formulario")
ventana.geometry("440x250")

var_modo = tk.StringVar(value="Balanceado")
var_notif = tk.BooleanVar(value=True)

tk.Label(ventana, text="Modo de operación:", font=("Segoe UI", 10, "bold")).pack(
    anchor="w", padx=16, pady=(12, 4)
)

marco_radios = tk.Frame(ventana)
marco_radios.pack(anchor="w", padx=24)

for opcion in ("Económico", "Balanceado", "Alto rendimiento"):
    tk.Radiobutton(
        marco_radios, text=opcion, variable=var_modo, value=opcion
    ).pack(side="left", padx=(0, 12))

tk.Checkbutton(
    ventana, text="Activar alertas del sistema", variable=var_notif
).pack(anchor="w", padx=16, pady=(10, 6))

marco_extra = tk.Frame(ventana)
marco_extra.pack(anchor="w", padx=16, pady=4)

tk.Label(marco_extra, text="Prioridad:").pack(side="left", padx=(0, 6))
combo_nivel = ttk.Combobox(
    marco_extra, values=["Baja", "Media", "Alta"], state="readonly", width=12
)
combo_nivel.current(1)
combo_nivel.pack(side="left", padx=(0, 16))

tk.Label(marco_extra, text="Reintentos:").pack(side="left", padx=(0, 6))
spin_reintentos = tk.Spinbox(marco_extra, from_=1, to=10, width=5)
spin_reintentos.pack(side="left")

tk.Button(
    ventana, text="Aplicar configuración", command=enviar_configuracion
).pack(pady=12)

lbl_resumen = tk.Label(ventana, text="", justify="left", font=("Segoe UI", 9))
lbl_resumen.pack(anchor="w", padx=16)

ventana.mainloop()
