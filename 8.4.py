import tkinter as tk
from tkinter import messagebox, ttk


class CuadrosDialogo:

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Cuadros de diálogo")
        self.ventana.geometry("350x200")

        self.inicio()

    def inicio(self):

        # 1. Cuadro de mensaje
        messagebox.showinfo(
            "Mensaje de información",
            "Este es un mensaje de información"
        )

        # 2. Cuadro de confirmación
        respuesta = messagebox.askyesnocancel(
            "Confirmación",
            "¿Desea continuar?"
        )

        if respuesta is True:
            self.cuadro_entrada()

        elif respuesta is False:
            messagebox.showwarning(
                "Advertencia",
                "Seleccionó No"
            )

        else:
            messagebox.showinfo(
                "Información",
                "Seleccionó Cancelar"
            )

        self.ventana.destroy()

    def cuadro_entrada(self):

        # Ventana de entrada
        dialogo = tk.Toplevel(self.ventana)
        dialogo.title("Lenguajes")
        dialogo.geometry("280x130")
        dialogo.transient(self.ventana)
        dialogo.grab_set()

        tk.Label(
            dialogo,
            text="Seleccionar lenguaje:"
        ).pack(pady=10)

        # Lista desplegable
        lenguaje = ttk.Combobox(
            dialogo,
            values=["Java", "Python", "C++"],
            state="readonly"
        )

        lenguaje.set("Seleccione")
        lenguaje.pack(pady=5)

        def aceptar():
            seleccion = lenguaje.get()

            if seleccion == "Seleccione":
                messagebox.showwarning(
                    "Advertencia",
                    "Debe seleccionar un lenguaje"
                )
            else:
                messagebox.showinfo(
                    "Resultado",
                    "Lenguaje seleccionado: " + seleccion
                )
                dialogo.destroy()

        tk.Button(
            dialogo,
            text="Aceptar",
            command=aceptar
        ).pack(pady=10)

        dialogo.wait_window()


if __name__ == "__main__":
    aplicacion = CuadrosDialogo()
    aplicacion.ventana.mainloop()