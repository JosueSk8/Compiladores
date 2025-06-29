import tkinter as tk
from tkinter import messagebox

# Variable para guardar la cadena
sigma_resultado = None

def procesar_sigma():
    global sigma_resultado
    sigma = entrada_texto.get("1.0", tk.END).strip()
    if not sigma:
        messagebox.showwarning("Advertencia", "Por favor, ingresa una cadena sigma.")
        return
    sigma_resultado = sigma
    ventana.destroy()  # Cerrar la ventana cuando se obtiene la cadena

def mostrar_interfaz():
    global entrada_texto, ventana, sigma_resultado
    sigma_resultado = None

    ventana = tk.Tk()
    ventana.title("Ingresar cadena sigma")
    ventana.geometry("800x500")

    etiqueta = tk.Label(ventana, text="Ingrese una cadena sigma (gramática):", font=("Arial", 14))
    etiqueta.pack(pady=10)

    entrada_texto = tk.Text(ventana, height=18, width=90, font=("Consolas", 12), wrap=tk.WORD)
    entrada_texto.pack(padx=10)

    boton_procesar = tk.Button(
        ventana,
        text="Procesar",
        command=procesar_sigma,
        font=("Arial", 12, "bold"),
        bg="green",
        fg="white",
        padx=10,
        pady=5
    )
    boton_procesar.pack(pady=15)

    ventana.mainloop()
    return sigma_resultado  # Devolver sigma después de cerrar ventana


