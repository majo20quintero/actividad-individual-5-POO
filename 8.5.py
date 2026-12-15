
import tkinter as tk


class AdministradoresDiseno:

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Administradores de diseño")
        self.ventana.geometry("350x350")

        self.inicio()

    def inicio(self):

        tk.Label(
            self.ventana,
            text="TIPOS DE LAYOUTS",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        tk.Button(
            self.ventana, text="BorderLayout",
            command=self.border_layout
        ).pack(pady=5)

        tk.Button(
            self.ventana, text="BoxLayout",
            command=self.box_layout
        ).pack(pady=5)

        tk.Button(
            self.ventana, text="GridBagLayout",
            command=self.gridbag_layout
        ).pack(pady=5)

        tk.Button(
            self.ventana, text="FlowLayout",
            command=self.flow_layout
        ).pack(pady=5)

        tk.Button(
            self.ventana, text="CardLayout",
            command=self.card_layout
        ).pack(pady=5)

        tk.Button(
            self.ventana, text="GridLayout",
            command=self.grid_layout
        ).pack(pady=5)

    # 1. BORDER LAYOUT
    def border_layout(self):

        ventana = tk.Toplevel(self.ventana)
        ventana.title("BorderLayout")
        ventana.geometry("400x250")

        tk.Button(ventana, text="Boton 1").pack(
            side="top", fill="x"
        )

        tk.Button(ventana, text="Boton 2").pack(
            side="bottom", fill="x"
        )

        tk.Button(ventana, text="Boton 3").pack(
            side="right", fill="y"
        )

        tk.Button(ventana, text="Boton 4").pack(
            side="left", fill="y"
        )

        tk.Button(ventana, text="Boton 4").pack(
            expand=True, fill="both"
        )

    # 2. BOX LAYOUT
    def box_layout(self):

        ventana = tk.Toplevel(self.ventana)
        ventana.title("BoxLayout")
        ventana.geometry("400x250")

        tk.Label(
            ventana, text="Distribución vertical"
        ).pack()

        marco_vertical = tk.Frame(ventana)
        marco_vertical.pack(side="left", padx=20)

        for i in range(1, 6):
            tk.Button(
                marco_vertical,
                text=f"Botón {i}"
            ).pack(fill="x")

        tk.Label(
            ventana, text="Distribución horizontal"
        ).pack()

        marco_horizontal = tk.Frame(ventana)
        marco_horizontal.pack(side="top", pady=20)

        for i in range(1, 6):
            tk.Button(
                marco_horizontal,
                text=f"Botón {i}"
            ).pack(side="left")

    # 3. GRIDBAG LAYOUT
    def gridbag_layout(self):

        ventana = tk.Toplevel(self.ventana)
        ventana.title("GridBagLayout")
        ventana.geometry("400x180")

        ventana.grid_columnconfigure(1, weight=1)

        tk.Label(
            ventana, text="Login:"
        ).grid(row=0, column=0, padx=5, pady=5)

        tk.Entry(
            ventana
        ).grid(row=0, column=1, sticky="ew", padx=5)

        tk.Label(
            ventana, text="Password:"
        ).grid(row=1, column=0, padx=5, pady=5)

        tk.Entry(
            ventana, show="*"
        ).grid(row=1, column=1, sticky="ew", padx=5)

        tk.Button(
            ventana, text="Ok"
        ).grid(row=2, column=0, pady=10)

        tk.Button(
            ventana, text="Cancelar"
        ).grid(row=2, column=1, pady=10)

    # 4. FLOW LAYOUT
    def flow_layout(self):

        ventana = tk.Toplevel(self.ventana)
        ventana.title("FlowLayout")
        ventana.geometry("400x150")

        for i in range(1, 6):
            tk.Button(
                ventana,
                text=f"Botón {i}"
            ).pack(side="left", padx=5, pady=10)

    # 5. CARD LAYOUT
    def card_layout(self):

        ventana = tk.Toplevel(self.ventana)
        ventana.title("CardLayout")
        ventana.geometry("300x200")

        panel1 = tk.Frame(ventana, bg="lightblue")
        panel2 = tk.Frame(ventana, bg="lightgreen")

        for panel in (panel1, panel2):
            panel.place(
                x=0, y=0, width=300, height=200
            )

        tk.Label(
            panel1, text="Panel 1",
            bg="lightblue"
        ).pack(pady=30)

        tk.Button(
            panel1, text="Ir al Panel 2",
            command=panel2.tkraise
        ).pack()

        tk.Label(
            panel2, text="Panel 2",
            bg="lightgreen"
        ).pack(pady=30)

        tk.Button(
            panel2, text="Volver al Panel 1",
            command=panel1.tkraise
        ).pack()

        panel1.tkraise()

    # 6. GRID LAYOUT
    def grid_layout(self):

        ventana = tk.Toplevel(self.ventana)
        ventana.title("GridLayout")
        ventana.geometry("350x250")

        for i in range(3):
            ventana.grid_rowconfigure(i, weight=1)

        for j in range(2):
            ventana.grid_columnconfigure(j, weight=1)

        for i in range(5):
            tk.Button(
                ventana,
                text=f"Botón {i + 1}"
            ).grid(
                row=i // 2,
                column=i % 2,
                sticky="nsew",
                padx=2,
                pady=2
            )

    def ejecutar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    aplicacion = AdministradoresDiseno()
    aplicacion.ejecutar()
