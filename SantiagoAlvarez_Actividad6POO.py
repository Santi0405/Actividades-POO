##Punto 1
import os
import tkinter as tk
from tkinter import messagebox


class Contacto:
    def __init__(self, nombre, numero):
        self.nombre = nombre
        self.numero = numero

    def convertir_linea(self):
        return f"{self.nombre}!{self.numero}"


class GestorContactos:
    def __init__(self, archivo="friendsContact.txt", temporal="temp.txt"):
        self.archivo = archivo
        self.temporal = temporal

    def cargar(self):
        if not os.path.exists(self.archivo):
            open(self.archivo, "w", encoding="utf-8").close()
        contactos = []
        with open(self.archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea:
                    nombre, numero = linea.rsplit("!", 1)
                    contactos.append(Contacto(nombre, numero))
        return contactos

    def reescribir(self, contactos):
        with open(self.temporal, "w", encoding="utf-8") as temporal:
            for contacto in contactos:
                temporal.write(contacto.convertir_linea() + "\n")
        os.replace(self.temporal, self.archivo)

    def buscar(self, contactos, nombre):
        for i, contacto in enumerate(contactos):
            if contacto.nombre == nombre:
                return i
        return -1

    def crear(self, nombre, numero):
        contactos = self.cargar()
        for contacto in contactos:
            if contacto.nombre == nombre or contacto.numero == numero:
                raise ValueError("El nombre o el número ya existen.")
        with open(self.archivo, "a", encoding="utf-8") as archivo:
            archivo.write(Contacto(nombre, numero).convertir_linea() + "\n")

    def leer(self):
        return self.cargar()

    def actualizar(self, nombre, numero):
        contactos = self.cargar()
        posicion = self.buscar(contactos, nombre)
        if posicion == -1:
            raise ValueError("El nombre ingresado no existe.")
        contactos[posicion].numero = numero
        self.reescribir(contactos)

    def eliminar(self, nombre):
        contactos = self.cargar()
        posicion = self.buscar(contactos, nombre)
        if posicion == -1:
            raise ValueError("El nombre ingresado no existe.")
        del contactos[posicion]
        self.reescribir(contactos)


class Ventana(tk.Tk):
    def __init__(self):
        super().__init__()
        self.gestor = GestorContactos()
        self.title("Contactos - CRUD")
        self.resizable(False, False)

        tk.Label(self, text="Nombre:").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        self.nombre = tk.Entry(self, width=30)
        self.nombre.grid(row=0, column=1, padx=10)
        tk.Label(self, text="Número:").grid(row=1, column=0, sticky="w", padx=10, pady=4)
        self.numero = tk.Entry(self, width=30)
        self.numero.grid(row=1, column=1, padx=10)

        botones = tk.Frame(self)
        botones.grid(row=2, column=0, columnspan=2, pady=10)
        tk.Button(botones, text="Create", width=9, command=self.crear).pack(side="left", padx=4)
        tk.Button(botones, text="Read", width=9, command=self.leer).pack(side="left", padx=4)
        tk.Button(botones, text="Update", width=9, command=self.actualizar).pack(side="left", padx=4)
        tk.Button(botones, text="Delete", width=9, command=self.eliminar).pack(side="left", padx=4)

        self.salida = tk.Text(self, height=12, width=44, state="disabled")
        self.salida.grid(row=3, column=0, columnspan=2, padx=10, pady=(0, 10))
        self.leer()

    def ejecutar(self, operacion, requiere_numero, mensaje):
        nombre = self.nombre.get().strip()
        numero = self.numero.get().strip()
        try:
            if nombre == "" or "!" in nombre:
                raise ValueError("Ingrese un nombre válido (sin el símbolo !).")
            if requiere_numero and not numero.isdigit():
                raise ValueError("El número debe contener solo dígitos.")
            operacion(nombre, numero)
        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return
        except OSError:
            messagebox.showerror("Error", "No se pudo acceder al archivo.")
            return
        messagebox.showinfo("Mensaje", mensaje)
        self.nombre.delete(0, tk.END)
        self.numero.delete(0, tk.END)
        self.leer()

    def crear(self):
        self.ejecutar(self.gestor.crear, True, "Amigo agregado.")

    def actualizar(self):
        self.ejecutar(self.gestor.actualizar, True, "Amigo actualizado.")

    def eliminar(self):
        self.ejecutar(lambda nombre, numero: self.gestor.eliminar(nombre), False, "Amigo eliminado.")

    def leer(self):
        try:
            contactos = self.gestor.leer()
        except OSError:
            messagebox.showerror("Error", "No se pudo leer el archivo.")
            return
        texto = "".join(f"Nombre del amigo: {c.nombre}\nNúmero de contacto: {c.numero}\n\n" for c in contactos)
        self.salida.config(state="normal")
        self.salida.delete("1.0", tk.END)
        self.salida.insert(tk.END, texto if texto else "No hay contactos guardados.")
        self.salida.config(state="disabled")


ventana = Ventana()
ventana.mainloop()