
"""
Sistema de registro y control de aportes de una asociación de empleados.
Práctica 01 - Estructura de Datos - Universidad Estatal Amazónica.

Estructuras utilizadas:
- Vector: almacena objetos Empleado.
- Matriz: guarda los aportes de los 12 meses.
- Registro: clase Empleado agrupa los datos de cada integrante.
- POO: clases Empleado y SistemaAportes.
"""

MESES = (
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
)


# ==========================================================
# CLASE EMPLEADO
# ==========================================================

class Empleado:
    """Representa los datos personales de un integrante."""

    def __init__(self, cedula: str, nombres: str, cargo: str):
        self.__cedula = cedula
        self.__nombres = nombres
        self.__cargo = cargo
        self.__inicial_cargo = cargo[0].upper()
        self.__activo = True

    @property
    def cedula(self):
        return self.__cedula

    @property
    def nombres(self):
        return self.__nombres

    @property
    def cargo(self):
        return self.__cargo

    @property
    def inicial_cargo(self):
        return self.__inicial_cargo

    @property
    def activo(self):
        return self.__activo

    def __str__(self):
        estado = "Activo" if self.__activo else "Inactivo"
        return (
            f"Cédula: {self.__cedula} | "
            f"Nombre: {self.__nombres} | "
            f"Cargo: {self.__cargo} | "
            f"Inicial: {self.__inicial_cargo} | "
            f"Estado: {estado}"
        )


# ==========================================================
# CLASE SISTEMA DE APORTES
# ==========================================================

class SistemaAportes:
    """Administra empleados y sus aportes mensuales."""

    def __init__(self):
        # VECTOR: almacena los empleados.
        self.__empleados = []

        # MATRIZ: una fila por empleado y 12 columnas por mes.
        # 0.0 representa un aporte pendiente.
        self.__matriz_aportes = []

    @property
    def cantidad_empleados(self):
        return len(self.__empleados)

    def registrar_empleado(self, cedula, nombres, cargo):
        # Evitar cédulas duplicadas.
        if any(emp.cedula == cedula for emp in self.__empleados):
            raise ValueError("Ya existe un empleado con esa cédula.")

        empleado = Empleado(cedula, nombres, cargo)

        self.__empleados.append(empleado)

        # Crear una fila con 12 aportes pendientes.
        self.__matriz_aportes.append([0.0 for _ in range(12)])

        return True

    def buscar_indice(self, cedula):
        for indice, empleado in enumerate(self.__empleados):
            if empleado.cedula == cedula:
                return indice

        return -1

    def registrar_aporte(self, cedula, numero_mes, valor):
        indice = self.buscar_indice(cedula)

        if indice == -1:
            raise ValueError("No existe un empleado con esa cédula.")

        if not 1 <= numero_mes <= 12:
            raise ValueError("El mes debe estar entre 1 y 12.")

        if valor <= 0:
            raise ValueError("El aporte debe ser mayor que cero.")

        columna = numero_mes - 1

        if self.__matriz_aportes[indice][columna] > 0:
            raise ValueError(
                "Ese empleado ya tiene un aporte registrado para ese mes."
            )

        self.__matriz_aportes[indice][columna] = round(valor, 2)

    def obtener_empleados(self):
        return self.__empleados.copy()

    def estado_mes(self, indice, numero_mes):
        """Devuelve True si el aporte está pagado."""
        return self.__matriz_aportes[indice][numero_mes - 1] > 0

    def visualizar_registros(self):
        if not self.__empleados:
            print("\nNo existen empleados registrados.")
            return

        print("\n" + "=" * 90)
        print("LISTADO DE EMPLEADOS Y APORTES")
        print("=" * 90)

        for i, empleado in enumerate(self.__empleados):
            print(f"\n{empleado}")

            fila = self.__matriz_aportes[i]

            for j, mes in enumerate(MESES):
                estado = (
                    "Al día" if self.estado_mes(i, j + 1)
                    else "Pendiente"
                )

                print(
                    f"  {mes:<12}: ${fila[j]:>8.2f} ({estado})"
                )

        print("=" * 90)

    def consultar_empleado(self, cedula):
        indice = self.buscar_indice(cedula)

        if indice == -1:
            print("\nNo se encontró un empleado con esa cédula.")
            return

        empleado = self.__empleados[indice]
        fila = self.__matriz_aportes[indice]

        print("\nRESULTADO DE LA CONSULTA")
        print(empleado)
        print("-" * 65)

        for j, mes in enumerate(MESES):
            estado = (
                "Al día" if self.estado_mes(indice, j + 1)
                else "Pendiente"
            )

            print(f"{mes:<12} ${fila[j]:>8.2f}  {estado}")

        print(f"\nTotal aportado: ${sum(fila):.2f}")

    def mostrar_reporte(self):
        if not self.__empleados:
            print("\nNo hay datos para generar el reporte.")
            return

        print("\n" + "=" * 110)
        print("REPORTE DE APORTES POR INTEGRANTE Y MES")
        print("=" * 110)

        encabezado = (
            f"{'Empleado':<22}"
            + "".join(f"{m[:3]:>9}" for m in MESES)
            + f"{'TOTAL':>12}"
        )

        print(encabezado)
        print("-" * len(encabezado))

        totales_meses = [0.0] * 12
        total_general = 0.0
        cantidad_pagados = 0
        cantidad_pendientes = 0

        for i, empleado in enumerate(self.__empleados):
            fila = self.__matriz_aportes[i]
            total_empleado = sum(fila)

            total_general += total_empleado

            print(
                f"{empleado.nombres[:21]:<22}"
                + "".join(f"{valor:>9.2f}" for valor in fila)
                + f"{total_empleado:>12.2f}"
            )

            for j, valor in enumerate(fila):
                totales_meses[j] += valor

                if valor > 0:
                    cantidad_pagados += 1
                else:
                    cantidad_pendientes += 1

        print("-" * len(encabezado))

        print(
            f"{'TOTAL MES':<22}"
            + "".join(f"{valor:>9.2f}" for valor in totales_meses)
            + f"{total_general:>12.2f}"
        )

        total_celdas = len(self.__empleados) * 12

        promedio_general = (
            total_general / total_celdas if total_celdas else 0.0
        )

        promedio_por_empleado = (
            total_general / len(self.__empleados)
        )

        print("\nRESUMEN")
        print(f"Empleados registrados: {len(self.__empleados)}")
        print(f"Total recaudado: ${total_general:.2f}")
        print(
            f"Promedio por empleado (12 meses): "
            f"${promedio_por_empleado:.2f}"
        )
        print(
            f"Promedio por casilla empleado-mes: "
            f"${promedio_general:.2f}"
        )
        print(f"Aportes al día: {cantidad_pagados}")
        print(f"Aportes pendientes: {cantidad_pendientes}")
        print("=" * 110)


# ==========================================================
# FUNCIONES PARA VALIDAR LOS DATOS
# ==========================================================

def leer_texto(mensaje):
    while True:
        valor = input(mensaje).strip()

        if valor:
            return valor

        print("Error: el campo no puede quedar vacío.")


def leer_cedula():
    while True:
        cedula = input("Ingrese la cédula (10 dígitos): ").strip()

        if cedula.isdigit() and len(cedula) == 10:
            return cedula

        print(
            "Error: la cédula debe contener exactamente 10 dígitos."
        )


def leer_mes():
    while True:
        try:
            numero_mes = int(
                input("Ingrese el número del mes (1-12): ")
            )

            if 1 <= numero_mes <= 12:
                return numero_mes

            print("Error: el mes debe estar entre 1 y 12.")

        except ValueError:
            print("Error: debe ingresar un número entero.")


def leer_valor():
    while True:
        try:
            valor = float(
                input("Ingrese el valor del aporte ($): ")
            )

            if valor > 0:
                return round(valor, 2)

            print("Error: el aporte debe ser mayor que cero.")

        except ValueError:
            print("Error: ingrese una cantidad numérica válida.")


# ==========================================================
# MENÚ PARA REGISTRAR EMPLEADOS Y APORTES
# ==========================================================

def registrar_menu(sistema):

    while True:
        print("\n--- REGISTRO ---")
        print("1. Registrar nuevo empleado")
        print("2. Registrar aporte a empleado existente")
        print("3. Volver al menú principal")

        opcion = input("Seleccione: ").strip()

        if opcion == "1":

            cedula = leer_cedula()
            nombres = leer_texto("Ingrese nombres y apellidos: ")
            cargo = leer_texto("Ingrese el cargo: ")

            try:
                sistema.registrar_empleado(
                    cedula, nombres, cargo
                )

                print("Empleado registrado correctamente.")

                respuesta = input(
                    "¿Desea registrar un aporte ahora? (s/n): "
                ).strip().lower()

                if respuesta == "s":
                    mes = leer_mes()
                    valor = leer_valor()

                    sistema.registrar_aporte(
                        cedula, mes, valor
                    )

                    print("Aporte registrado correctamente.")

            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "2":

            if sistema.cantidad_empleados == 0:
                print("Primero debe registrar un empleado.")
                continue

            cedula = leer_cedula()
            mes = leer_mes()
            valor = leer_valor()

            try:
                sistema.registrar_aporte(
                    cedula, mes, valor
                )

                print("Aporte registrado correctamente.")

            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "3":
            break

        else:
            print("Opción no válida. Seleccione 1, 2 o 3.")


# ==========================================================
# MENÚ PRINCIPAL
# ==========================================================

def ejecutar():

    sistema = SistemaAportes()

    while True:

        print("\n" + "=" * 55)
        print(" SISTEMA DE REGISTRO Y CONTROL DE APORTES")
        print("       ASOCIACIÓN DE EMPLEADOS")
        print("=" * 55)

        print("1. Registrar empleados y aportes")
        print("2. Visualizar empleados y aportes")
        print("3. Consultar empleado por cédula")
        print("4. Mostrar reporte de resumen")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_menu(sistema)

        elif opcion == "2":
            sistema.visualizar_registros()

        elif opcion == "3":

            if sistema.cantidad_empleados == 0:
                print("Primero debe registrar empleados.")

            else:
                sistema.consultar_empleado(leer_cedula())

        elif opcion == "4":
            sistema.mostrar_reporte()

        elif opcion == "5":
            print(
                "Gracias por utilizar el sistema. ¡Hasta pronto!"
            )
            break

        else:
            print(
                "Opción no válida. Ingrese un número del 1 al 5."
            )


# ==========================================================
# INICIO DEL PROGRAMA
# ==========================================================

if __name__ == "__main__":
    ejecutar()
