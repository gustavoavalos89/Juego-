import tkinter as tk
from tkinter import messagebox
import random

# Función para verificar el número
def verificar_numero():
    try:
        intento = int(entry.get())
        if intento < 1 or intento > 50:
            messagebox.showwarning("Advertencia", "Por favor, ingresa un número entre 1 y 50.")
        elif intento < numero_secreto:
            resultado.set("¡Demasiado bajo! Intenta de nuevo.")
        elif intento > numero_secreto:
            resultado.set("¡Demasiado alto! Intenta de nuevo.")
        else:
            resultado.set("¡Felicidades! Adivinaste el número.")
            messagebox.showinfo("¡Ganaste!", f"¡Adivinaste el número {numero_secreto} correctamente!")
            reiniciar_juego()
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número válido.")

# Función para reiniciar el juego
def reiniciar_juego():
    global numero_secreto
    numero_secreto = random.randint(1, 50)
    resultado.set("¡Adivina un número entre 1 y 50!")
    entry.delete(0, tk.END)

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Juego: Adivina el Número")
ventana.geometry("400x300")

# Número secreto
numero_secreto = random.randint(1, 50)

# Widgets de la interfaz
tk.Label(ventana, text="¡Adivina el número entre 1 y 50!", font=("Arial", 14)).pack(pady=10), 

entry = tk.Entry(ventana, font=("Arial", 12), justify="center")
entry.pack(pady=5)

tk.Button(ventana, text="Verificar", command=verificar_numero, font=("Arial", 12)).pack(pady=5)
ventana.configure(background="lightblue")

resultado = tk.StringVar()
resultado.set("¡Adivina un número entre 1 y 50!")
tk.Label(ventana, textvariable=resultado, font=("Arial", 12)).pack(pady=10)

tk.Button(ventana, text="Reiniciar Juego", command=reiniciar_juego, font=("Arial", 12)).pack(pady=5)

# Iniciar el bucle principal
ventana.mainloop()

