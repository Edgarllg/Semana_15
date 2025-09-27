import tkinter as tk
from tkinter import ttk, messagebox

class ListaTareasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas con Menú de Opciones")
        self.root.geometry("600x400")

        # --- Entrada de nueva tarea ---
        frame_input = tk.Frame(root)
        frame_input.pack(pady=10)

        tk.Label(frame_input, text="Nueva tarea:").grid(row=0, column=0, padx=5)
        self.entry_tarea = tk.Entry(frame_input, width=30)
        self.entry_tarea.grid(row=0, column=1, padx=5)

        tk.Label(frame_input, text="Prioridad:").grid(row=0, column=2, padx=5)
        self.combo_prioridad = ttk.Combobox(frame_input, values=["Normal", "Urgente"], state="readonly", width=10)
        self.combo_prioridad.grid(row=0, column=3, padx=5)
        self.combo_prioridad.set("Normal")

        self.btn_add = tk.Button(frame_input, text="Añadir Tarea", command=self.agregar_tarea)
        self.btn_add.grid(row=0, column=4, padx=5)

        # --- Treeview (lista de tareas con columnas) ---
        columnas = ("Tarea", "Prioridad", "Completada")
        self.tree = ttk.Treeview(root, columns=columnas, show="headings", height=10)
        self.tree.pack(pady=10, fill="both", expand=True)

        # Encabezados
        self.tree.heading("Tarea", text="Tarea")
        self.tree.heading("Prioridad", text="Prioridad")
        self.tree.heading("Completada", text="Completada")

        # Ancho de columnas
        self.tree.column("Tarea", width=250, anchor="center")
        self.tree.column("Prioridad", width=100, anchor="center")
        self.tree.column("Completada", width=100, anchor="center")

        # --- Botones de acciones ---
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        self.btn_completar = tk.Button(frame_botones, text="Marcar como Completada", command=self.completar_tarea)
        self.btn_completar.grid(row=0, column=0, padx=5)

        self.btn_eliminar = tk.Button(frame_botones, text="Eliminar Tarea", command=self.eliminar_tarea)
        self.btn_eliminar.grid(row=0, column=1, padx=5)

        # --- Eventos extra ---
        self.entry_tarea.bind("<Return>", self.agregar_tarea)  # Enter para añadir
        self.tree.bind("<Double-1>", self.completar_tarea)     # Doble clic para completar

    def agregar_tarea(self, event=None):
        tarea = self.entry_tarea.get()
        prioridad = self.combo_prioridad.get()
        if tarea:
            self.tree.insert("", "end", values=(tarea, prioridad, "✘"))
            self.entry_tarea.delete(0, tk.END)
        else:
            messagebox.showwarning("Advertencia", "Debes escribir una tarea antes de añadir.")

    def completar_tarea(self, event=None):
        seleccionado = self.tree.selection()
        if seleccionado:
            for item in seleccionado:
                tarea, prioridad, estado = self.tree.item(item, "values")
                if estado == "✔":
                    messagebox.showinfo("Info", "La tarea ya está completada.")
                else:
                    self.tree.item(item, values=(tarea, prioridad, "✔"))
        else:
            messagebox.showwarning("Advertencia", "Selecciona una tarea para completar.")

    def eliminar_tarea(self):
        seleccionado = self.tree.selection()
        if seleccionado:
            for item in seleccionado:
                self.tree.delete(item)
        else:
            messagebox.showwarning("Advertencia", "Selecciona una tarea para eliminar.")

# --- Programa principal ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ListaTareasApp(root)
    root.mainloop()