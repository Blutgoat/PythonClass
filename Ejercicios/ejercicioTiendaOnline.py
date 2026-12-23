import tkinter as tk
from tkinter import messagebox

def registrar_cliente():
    cliente = []
    nombre = entry_nombre.get()
    duracion = entry_duracion.get()
    tarifa = entry_tarifa.get()
    vista_al_mar = var_vista.get()
    
    if not nombre or not duracion or not tarifa:
        messagebox.showwarning("Advertencia", "Todos los campos deben ser llenados")
        return
    
    cliente.append(nombre)
    cliente.append(duracion)
    cliente.append(tarifa)
    cliente.append(vista_al_mar)
    
    info = f"Nombre del cliente: {cliente[0]}\nDuración de la estancia: {cliente[1]}\nTarifa diaria: {cliente[2]}\nHabitación con vista al mar: {'Sí' if cliente[3] else 'No'}"
    messagebox.showinfo("Registro Exitoso", info)

def on_button_click():
    messagebox.showinfo("Información", "¡Botón presionado!")

# Crear la ventana principal
root = tk.Tk()
root.title("Sistema de Reserva del Hotel NH")
root.geometry("400x300")  # Tamaño de la ventana

# Etiquetas y campos de entrada
label_nombre = tk.Label(root, text="Nombre del cliente:")
label_nombre.pack()
entry_nombre = tk.Entry(root)
entry_nombre.pack()

label_duracion = tk.Label(root, text="Duración Estancia:")
label_duracion.pack()
entry_duracion = tk.Entry(root)
entry_duracion.pack()

label_tarifa = tk.Label(root, text="Tarifa diaria:")
label_tarifa.pack()
entry_tarifa = tk.Entry(root)
entry_tarifa.pack()

# Checkbox para vista al mar
var_vista = tk.BooleanVar()
check_vista = tk.Checkbutton(root, text="Habitación con vista al mar", variable=var_vista)
check_vista.pack()

# Botón para registrar cliente
button_registrar = tk.Button(root, text="Registrar Cliente", command=registrar_cliente)
button_registrar.pack(pady=10)

# Ejecutar la aplicación
root.mainloop()
