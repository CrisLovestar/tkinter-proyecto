import tkinter as tk
from tkinter import filedialog, messagebox


class EditorNotasSimple:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("05 - Menús, diálogos y archivos")
        self.root.geometry("500x340")

        self.texto = tk.Text(root, wrap="word", font=("Consolas", 11))
        self.texto.pack(fill="both", expand=True, padx=10, pady=10)

        barra_menu = tk.Menu(root)
        menu_archivo = tk.Menu(barra_menu, tearoff=0)
        menu_archivo.add_command(label="Abrir...", command=self.abrir_archivo)
        menu_archivo.add_command(label="Guardar como...", command=self.guardar_archivo)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Limpiar área", command=self.limpiar_texto)
        menu_archivo.add_command(label="Salir", command=root.quit)

        barra_menu.add_cascade(label="Archivo", menu=menu_archivo)
        root.config(menu=barra_menu)

    def abrir_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if not ruta:
            return

        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

        self.texto.delete("1.0", tk.END)
        self.texto.insert("1.0", contenido)
        self.root.title(f"05 - {ruta}")

    def guardar_archivo(self):
        ruta = filedialog.asksaveasfilename(
            title="Guardar archivo",
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if not ruta:
            return

        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(self.texto.get("1.0", tk.END))

        messagebox.showinfo("Guardado", "El archivo se guardó correctamente.")

    def limpiar_texto(self):
        if messagebox.askyesno("Confirmar", "¿Deseas borrar todo el texto actual?"):
            self.texto.delete("1.0", tk.END)


if __name__ == "__main__":
    ventana = tk.Tk()
    EditorNotasSimple(ventana)
    ventana.mainloop()
