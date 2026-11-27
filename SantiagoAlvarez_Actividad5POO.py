##Punto 1
import os
import tkinter as tk
from enum import Enum
from tkinter import filedialog, messagebox, ttk


class TipoCargo(Enum):
    DIRECTIVO = "Directivo"
    ESTRATEGICO = "Estratégico"
    OPERATIVO = "Operativo"


class TipoGenero(Enum):
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"


class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia,
                 dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nomina(self):
        return (self.salario_dia * self.dias_trabajados + self.otros_ingresos
                - self.pagos_salud - self.aporte_pensiones)


class ListaEmpleados:
    def __init__(self):
        self.lista = []

    def agregar_empleado(self, empleado):
        self.lista.append(empleado)

    def calcular_total_nomina(self):
        return sum(e.calcular_nomina() for e in self.lista)

    def obtener_matriz(self):
        return [[e.nombre, e.apellidos, f"{e.calcular_nomina():.2f}"] for e in self.lista]

    def convertir_texto(self):
        texto = ""
        for e in self.lista:
            texto += (f"Nombre = {e.nombre}\n"
                      f"Apellidos = {e.apellidos}\n"
                      f"Cargo = {e.cargo.value}\n"
                      f"Género = {e.genero.value}\n"
                      f"Salario por día = ${e.salario_dia}\n"
                      f"Días trabajados = {e.dias_trabajados}\n"
                      f"Otros ingresos = ${e.otros_ingresos}\n"
                      f"Pagos salud = ${e.pagos_salud}\n"
                      f"Aportes pensiones = ${e.aporte_pensiones}\n"
                      f"Sueldo mensual = ${e.calcular_nomina():.2f}\n---------\n")
        texto += f"Total nómina = ${self.calcular_total_nomina():.2f}"
        return texto


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.empleados = ListaEmpleados()
        self.title("Nómina")
        self.geometry("300x150")
        self.resizable(False, False)
        barra = tk.Menu(self)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Agregar empleado", command=self.agregar_empleado)
        menu.add_command(label="Calcular nómina", command=self.calcular_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo", command=self.guardar_archivo)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)
        tk.Label(self, text="Nómina de empleados", font=("Arial", 14, "bold")).pack(expand=True)

    def agregar_empleado(self):
        VentanaAgregarEmpleado(self, self.empleados)

    def calcular_nomina(self):
        VentanaNomina(self, self.empleados)

    def guardar_archivo(self):
        carpeta = filedialog.askdirectory(title="Seleccione una carpeta")
        if carpeta:
            try:
                with open(os.path.join(carpeta, "Nómina.txt"), "w", encoding="utf-8") as archivo:
                    archivo.write(self.empleados.convertir_texto())
                messagebox.showinfo("Mensaje", f"El archivo de la nómina Nómina.txt se ha creado en {carpeta}")
            except OSError:
                messagebox.showerror("Error", "No se pudo crear el archivo")


class VentanaAgregarEmpleado(tk.Toplevel):
    def __init__(self, padre, lista):
        super().__init__(padre)
        self.lista = lista
        self.title("Agregar Empleado")
        self.resizable(False, False)
        self.genero = tk.StringVar(value=TipoGenero.MASCULINO.value)

        self.nombre = self.crear_campo("Nombre:", 0)
        self.apellidos = self.crear_campo("Apellidos:", 1)

        tk.Label(self, text="Cargo:").grid(row=2, column=0, sticky="w", padx=10, pady=4)
        self.cargo = ttk.Combobox(self, values=[c.value for c in TipoCargo], state="readonly", width=18)
        self.cargo.current(0)
        self.cargo.grid(row=2, column=1, padx=10)

        tk.Label(self, text="Género:").grid(row=3, column=0, sticky="w", padx=10, pady=4)
        marco = tk.Frame(self)
        marco.grid(row=3, column=1, sticky="w", padx=10)
        for g in TipoGenero:
            tk.Radiobutton(marco, text=g.value, variable=self.genero, value=g.value).pack(side="left")

        self.salario_dia = self.crear_campo("Salario por día:", 4)

        tk.Label(self, text="Días trabajados al mes:").grid(row=5, column=0, sticky="w", padx=10, pady=4)
        self.dias = tk.Spinbox(self, from_=1, to=31, width=5)
        self.dias.grid(row=5, column=1, sticky="w", padx=10)

        self.otros_ingresos = self.crear_campo("Otros ingresos:", 6)
        self.pagos_salud = self.crear_campo("Pagos por salud:", 7)
        self.aporte_pensiones = self.crear_campo("Aportes pensiones:", 8)

        botones = tk.Frame(self)
        botones.grid(row=9, column=0, columnspan=2, pady=10)
        tk.Button(botones, text="Agregar", width=10, command=self.agregar).pack(side="left", padx=5)
        tk.Button(botones, text="Borrar", width=10, command=self.limpiar).pack(side="left", padx=5)
        self.limpiar()

    def crear_campo(self, etiqueta, fila):
        tk.Label(self, text=etiqueta).grid(row=fila, column=0, sticky="w", padx=10, pady=4)
        campo = tk.Entry(self, width=21)
        campo.grid(row=fila, column=1, padx=10)
        return campo

    def limpiar(self):
        for campo in (self.nombre, self.apellidos, self.salario_dia, self.otros_ingresos,
                      self.pagos_salud, self.aporte_pensiones):
            campo.delete(0, tk.END)
        self.dias.delete(0, tk.END)
        self.dias.insert(0, "30")

    def agregar(self):
        try:
            nombre = self.nombre.get().strip()
            apellidos = self.apellidos.get().strip()
            if nombre == "" or apellidos == "":
                raise ValueError
            dias = int(self.dias.get())
            if dias < 1 or dias > 31:
                raise ValueError
            empleado = Empleado(nombre, apellidos, TipoCargo(self.cargo.get()),
                                TipoGenero(self.genero.get()), float(self.salario_dia.get()), dias,
                                float(self.otros_ingresos.get()), float(self.pagos_salud.get()),
                                float(self.aporte_pensiones.get()))
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de numero", parent=self)
            return
        self.lista.agregar_empleado(empleado)
        messagebox.showinfo("Mensaje", "El empleado ha sido agregado", parent=self)
        self.limpiar()


class VentanaNomina(tk.Toplevel):
    def __init__(self, padre, lista):
        super().__init__(padre)
        self.title("Nómina de Empleados")
        self.resizable(False, False)
        tk.Label(self, text="Lista de empleados:").pack(anchor="w", padx=20, pady=(10, 0))
        columnas = ("nombre", "apellidos", "sueldo")
        tabla = ttk.Treeview(self, columns=columnas, show="headings", height=6)
        for columna, titulo in zip(columnas, ("NOMBRE", "APELLIDOS", "SUELDO")):
            tabla.heading(columna, text=titulo)
            tabla.column(columna, width=110)
        for fila in lista.obtener_matriz():
            tabla.insert("", tk.END, values=fila)
        tabla.pack(padx=20, pady=5)
        tk.Label(self, text=f"Total nómina mensual = $ {lista.calcular_total_nomina():.2f}").pack(
            anchor="w", padx=20, pady=(5, 10))


ventana = VentanaPrincipal()
ventana.mainloop()


##Punto 2
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, simpledialog


class Huesped:
    def __init__(self, nombres, apellidos, documento_identidad):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_ingreso = None
        self.fecha_salida = None

    def obtener_dias_alojamiento(self):
        return (self.fecha_salida - self.fecha_ingreso).days


class Habitacion:
    def __init__(self, numero, disponible, precio_dia):
        self.numero = numero
        self.disponible = disponible
        self.precio_dia = precio_dia
        self.huesped = None


class Hotel:
    def __init__(self):
        self.habitaciones = [Habitacion(n, True, 120000 if n <= 5 else 160000) for n in range(1, 11)]

    def buscar_habitacion(self, numero):
        for habitacion in self.habitaciones:
            if habitacion.numero == numero:
                return habitacion
        return None

    def buscar_fecha_ingreso_habitacion(self, numero):
        habitacion = self.buscar_habitacion(numero)
        if habitacion is None or habitacion.huesped is None:
            return ""
        return habitacion.huesped.fecha_ingreso.strftime("%Y-%m-%d")

    def buscar_habitacion_ocupada(self, numero):
        habitacion = self.buscar_habitacion(numero)
        return habitacion is not None and not habitacion.disponible


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.hotel = Hotel()
        self.title("Hotel")
        self.geometry("300x150")
        self.resizable(False, False)
        barra = tk.Menu(self)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Consultar habitaciones", command=self.consultar_habitaciones)
        menu.add_command(label="Salida de huéspedes", command=self.salida_huespedes)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)
        tk.Label(self, text="Gestión del hotel", font=("Arial", 14, "bold")).pack(expand=True)

    def consultar_habitaciones(self):
        VentanaHabitaciones(self, self.hotel)

    def salida_huespedes(self):
        texto = simpledialog.askstring("Salida de huéspedes", "Ingrese número de habitación", parent=self)
        if texto is None:
            return
        try:
            numero = int(texto)
        except ValueError:
            messagebox.showerror("Error", "Número de habitación incorrecto", parent=self)
            return
        if not self.hotel.buscar_habitacion_ocupada(numero):
            messagebox.showerror("Error", "La habitación no está ocupada o no existe", parent=self)
            return
        VentanaSalida(self, self.hotel, numero)


class VentanaHabitaciones(tk.Toplevel):
    def __init__(self, padre, hotel):
        super().__init__(padre)
        self.hotel = hotel
        self.title("Habitaciones")
        self.resizable(False, False)
        cuadricula = tk.Frame(self)
        cuadricula.pack(padx=20, pady=10)
        self.estados = {}
        for habitacion in hotel.habitaciones:
            fila = (habitacion.numero - 1) % 5
            columna = ((habitacion.numero - 1) // 5) * 2
            tk.Label(cuadricula, text=f"Habitación {habitacion.numero}").grid(
                row=fila, column=columna, sticky="w", padx=10, pady=3)
            estado = tk.Label(cuadricula, width=14)
            estado.grid(row=fila, column=columna + 1, padx=10)
            self.estados[habitacion.numero] = estado
        seleccion = tk.Frame(self)
        seleccion.pack(pady=5)
        tk.Label(seleccion, text="Habitación a reservar:").pack(side="left", padx=5)
        self.campo = tk.Entry(seleccion, width=6)
        self.campo.pack(side="left", padx=5)
        tk.Button(self, text="Aceptar", width=12, command=self.aceptar).pack(pady=10)
        self.bind("<FocusIn>", lambda evento: self.actualizar())
        self.actualizar()

    def actualizar(self):
        for habitacion in self.hotel.habitaciones:
            if habitacion.disponible:
                self.estados[habitacion.numero].config(text="Disponible", fg="green")
            else:
                self.estados[habitacion.numero].config(text="No disponible", fg="red")

    def aceptar(self):
        try:
            numero = int(self.campo.get())
        except ValueError:
            messagebox.showerror("Error", "Número de habitación incorrecto", parent=self)
            return
        habitacion = self.hotel.buscar_habitacion(numero)
        if habitacion is None:
            messagebox.showerror("Error", "La habitación no existe", parent=self)
        elif not habitacion.disponible:
            messagebox.showerror("Error", "La habitación está ocupada", parent=self)
        else:
            VentanaIngreso(self, habitacion, self.actualizar)


class VentanaIngreso(tk.Toplevel):
    def __init__(self, padre, habitacion, actualizar):
        super().__init__(padre)
        self.habitacion = habitacion
        self.actualizar = actualizar
        self.title("Ingreso")
        self.resizable(False, False)
        tk.Label(self, text=f"Habitación: {habitacion.numero}").grid(
            row=0, column=0, columnspan=2, padx=10, pady=8)
        self.fecha = self.crear_campo("Fecha (aaaa-mm-dd):", 1)
        tk.Label(self, text="Huésped", font=("Arial", 10, "bold")).grid(
            row=2, column=0, columnspan=2, pady=4)
        self.nombre = self.crear_campo("Nombre:", 3)
        self.apellidos = self.crear_campo("Apellidos:", 4)
        self.documento = self.crear_campo("Doc. Identidad:", 5)
        botones = tk.Frame(self)
        botones.grid(row=6, column=0, columnspan=2, pady=10)
        tk.Button(botones, text="Aceptar", width=10, command=self.aceptar).pack(side="left", padx=5)
        tk.Button(botones, text="Cancelar", width=10, command=self.destroy).pack(side="left", padx=5)

    def crear_campo(self, etiqueta, fila):
        tk.Label(self, text=etiqueta).grid(row=fila, column=0, sticky="w", padx=10, pady=4)
        campo = tk.Entry(self, width=20)
        campo.grid(row=fila, column=1, padx=10)
        return campo

    def aceptar(self):
        fecha = self.fecha.get().strip()
        nombre = self.nombre.get().strip()
        apellidos = self.apellidos.get().strip()
        documento = self.documento.get().strip()
        if "" in (fecha, nombre, apellidos, documento):
            messagebox.showerror("Error", "Todos los campos son obligatorios", parent=self)
            return
        try:
            fecha_ingreso = datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado (aaaa-mm-dd)", parent=self)
            return
        try:
            documento_identidad = int(documento)
        except ValueError:
            messagebox.showerror("Error", "El documento de identidad debe ser numérico", parent=self)
            return
        huesped = Huesped(nombre, apellidos, documento_identidad)
        huesped.fecha_ingreso = fecha_ingreso
        self.habitacion.huesped = huesped
        self.habitacion.disponible = False
        messagebox.showinfo("Mensaje", "El huésped ha sido registrado correctamente", parent=self)
        self.actualizar()
        self.destroy()


class VentanaSalida(tk.Toplevel):
    def __init__(self, padre, hotel, numero):
        super().__init__(padre)
        self.habitacion = hotel.buscar_habitacion(numero)
        self.title("Salida huéspedes")
        self.resizable(False, False)
        tk.Label(self, text=f"Habitación: {numero}").grid(row=0, column=0, columnspan=2, padx=10, pady=8)
        tk.Label(self, text=f"Fecha de ingreso: {hotel.buscar_fecha_ingreso_habitacion(numero)}").grid(
            row=1, column=0, columnspan=2, padx=10, pady=4)
        tk.Label(self, text="Fecha de salida (aaaa-mm-dd):").grid(row=2, column=0, padx=10, pady=4)
        self.fecha_salida = tk.Entry(self, width=14)
        self.fecha_salida.grid(row=2, column=1, padx=10)
        tk.Button(self, text="Calcular", width=12, command=self.calcular).grid(
            row=3, column=0, columnspan=2, pady=8)
        self.dias = tk.Label(self, text="Cantidad de días: ")
        self.dias.grid(row=4, column=0, columnspan=2, pady=3)
        self.total = tk.Label(self, text="Total: $")
        self.total.grid(row=5, column=0, columnspan=2, pady=3)
        self.registrar = tk.Button(self, text="Registrar salida", width=15, state="disabled",
                                   command=self.registrar_salida)
        self.registrar.grid(row=6, column=0, columnspan=2, pady=10)

    def calcular(self):
        try:
            fecha_salida = datetime.strptime(self.fecha_salida.get().strip(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado (aaaa-mm-dd)", parent=self)
            return
        huesped = self.habitacion.huesped
        if fecha_salida <= huesped.fecha_ingreso:
            messagebox.showerror("Error", "La fecha de salida debe ser mayor a la fecha de ingreso", parent=self)
            return
        huesped.fecha_salida = fecha_salida
        dias = huesped.obtener_dias_alojamiento()
        total = dias * self.habitacion.precio_dia
        self.dias.config(text=f"Cantidad de días: {dias}")
        self.total.config(text="Total: $" + f"{total:,.0f}".replace(",", "."))
        self.registrar.config(state="normal")

    def registrar_salida(self):
        self.habitacion.disponible = True
        self.habitacion.huesped = None
        messagebox.showinfo("Mensaje", "La salida del huésped ha sido registrada", parent=self)
        self.destroy()


ventana = VentanaPrincipal()
ventana.mainloop()