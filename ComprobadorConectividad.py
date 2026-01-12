"""
La idea de este proyecto es crear un programa que pruebe la conectividad de sitios web.

Puedes usar los modulos urllib y tkinter para crear una interfaz gráfica de usuario (GUI) que
permita a los usuarios ingresar una dirección web. Después de haber recopilado la dirección
web del usuario, puedes pasarla a una función para devolver un código de estado HTTP para
el sitio web actual mediante la función .getcode() del módulo urllib.

En este ejemplo, simplemente determinamos si el código HTTP es 200. Si lo es, sabemos que
el sitio está funcionando; de lo contrario, informamos al usuario de que no está disponible.
"""

import tkinter as tk
from tkinter import messagebox
import urllib.request

# Crear la ventana
ventana = tk.Tk()
ventana.title("Comprobador de Conectividad")
ventana.geometry("400x200")

# Crear la etiqueta y el campo de entrada
etiqueta = tk.Label(ventana, text="Ingrese una URL:")
etiqueta.pack()
entrada = tk.Entry(ventana)
entrada.pack()

# Crear la función para comprobar la conectividad
def comprobar_conectividad():
    url = entrada.get()
    try:
        response = urllib.request.urlopen(url)
        if response.getcode() == 200:
            messagebox.showinfo("Resultado", "La URL es válida y está funcionando.")
        else:
            messagebox.showerror("Resultado", "La URL no es válida.")
    except:
        messagebox.showerror("Resultado", "La URL no es válida.")

# Crear el botón
boton = tk.Button(ventana, text="Comprobar", command=comprobar_conectividad)
boton.pack()

# Iniciar el bucle principal
ventana.mainloop()