import tkinter as tk


class AnimacionCanvas:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("03 - Canvas y animación")

        self.ancho = 500
        self.alto = 280
        self.dx = 4
        self.dy = 3
        self.corriendo = True

        self.canvas = tk.Canvas(
            root, width=self.ancho, height=self.alto, bg="#18181b", highlightthickness=0
        )
        self.canvas.pack(padx=12, pady=(12, 8))

        self.canvas.create_rectangle(
            20, 20, self.ancho - 20, self.alto - 20, outline="#3f3f46", dash=(4, 4)
        )
        self.pelota = self.canvas.create_oval(
            40, 40, 76, 76, fill="#38bdf8", outline=""
        )

        controles = tk.Frame(root)
        controles.pack(pady=(0, 12))

        self.btn_toggle = tk.Button(
            controles, text="Pausar", width=12, command=self.alternar_pausa
        )
        self.btn_toggle.pack(side="left", padx=6)

        tk.Button(
            controles, text="Cambiar color", width=12, command=self.cambiar_color
        ).pack(side="left", padx=6)

        self.colores = ["#38bdf8", "#f97316", "#4ade80", "#f43f5e", "#a78bfa"]
        self.idx_color = 0

        self.animar()

    def alternar_pausa(self):
        self.corriendo = not self.corriendo
        self.btn_toggle.config(text="Reanudar" if not self.corriendo else "Pausar")
        if self.corriendo:
            self.animar()

    def cambiar_color(self):
        self.idx_color = (self.idx_color + 1) % len(self.colores)
        self.canvas.itemconfig(self.pelota, fill=self.colores[self.idx_color])

    def animar(self):
        if not self.corriendo:
            return

        self.canvas.move(self.pelota, self.dx, self.dy)
        x1, y1, x2, y2 = self.canvas.coords(self.pelota)

        if x1 <= 20 or x2 >= self.ancho - 20:
            self.dx = -self.dx
        if y1 <= 20 or y2 >= self.alto - 20:
            self.dy = -self.dy

        self.root.after(16, self.animar)


if __name__ == "__main__":
    app = tk.Tk()
    AnimacionCanvas(app)
    app.mainloop()
