# examen_final.py
# Examen final - Gestión de pacientes con Árbol Binario de Búsqueda, archivos de texto y Git

class NodoPaciente:
    def __init__(self, dni, nombre, prioridad):
        self.dni = dni              # int
        self.nombre = nombre        # str
        self.prioridad = prioridad  # int (1 = baja, 2 = media, 3 = alta, por ejemplo)
        self.izq = None
        self.der = None


def insertar_paciente(raiz, paciente):
    """Inserta un paciente en el ABB ordenado por dni.
    Esta función YA está implementada para el examen.
    No modificar.
    """
    if raiz is None:
        return paciente

    if paciente.dni < raiz.dni:
        raiz.izq = insertar_paciente(raiz.izq, paciente)
    elif paciente.dni > raiz.dni:
        raiz.der = insertar_paciente(raiz.der, paciente)
    # Si el dni es igual, no insertamos duplicado (se podría actualizar, pero no es el objetivo aquí).
    return raiz


def cargar_pacientes_desde_archivo(ruta_archivo):
    """Lee el archivo pacientes.txt y construye el ABB de pacientes.
    Formato de cada línea: dni;nombre;prioridad
    """
    raiz = None

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if not linea:
                    continue

                partes = linea.split(";")
                if len(partes) != 3:
                    # Línea mal formada, se ignora
                    continue

                dni_str, nombre, prioridad_str = partes
                try:
                    dni = int(dni_str)
                    prioridad = int(prioridad_str)
                except ValueError:
                    # Datos inválidos, se ignora la línea
                    continue

                nuevo = NodoPaciente(dni, nombre, prioridad)
                raiz = insertar_paciente(raiz, nuevo)

    except FileNotFoundError:
        print(f"Archivo no encontrado: {ruta_archivo}")

    return raiz


# =======================
# FUNCIONES A COMPLETAR POR EL ESTUDIANTE
# =======================


def buscar_paciente(raiz, dni_busqueda):
    "Busqueda en ABB por el Dni"
    if raiz is None:
        return None
    
    if dni_busqueda < raiz.dni:
        return buscar_paciente(raiz.izq, dni_busqueda)

    elif dni_busqueda > raiz.dni:
        return buscar_paciente(raiz.der, dni_busqueda)

    else:  # son iguales
        return raiz


def mostrar_pacientes_inorden(raiz):
    "Busqueda en ABB por el Dni"
    if raiz is None:
        return

    mostrar_pacientes_inorden(raiz.izq)
    print(f"{raiz.dni} - {raiz.nombre} - Prioridad {raiz.prioridad}")
    mostrar_pacientes_inorden(raiz.der)



def generar_reporte_prioridad_alta(raiz, ruta_salida, prioridad_minima):
    "Genera archivo con pacientes cuya prioridad > = prioridad minima"
    def recorrer_y_guardar(nodo, archivo):
        if nodo is None:
            return 0

        total = 0
        total += recorrer_y_guardar(nodo.izq, archivo)

        if nodo.prioridad >= prioridad_minima:
            archivo.write(f"{nodo.dni};{nodo.nombre};{nodo.prioridad}\n")
            total += 1

        total += recorrer_y_guardar(nodo.der, archivo)
        return total

    with open(ruta_salida, "w", encoding="utf-8") as f:
        cantidad = recorrer_y_guardar(raiz, f)

    # OPCIONAL: agregar línea final
    with open(ruta_salida, "a", encoding="utf-8") as f:
        f.write(f"TOTAL_PACIENTES_REPORTE:{cantidad}\n")


def contar_pacientes_hoja(raiz):
    "Cuenta nodos hoja en el ABB"
    if raiz is None:
        return 0

    if raiz.izq is None and raiz.der is None:
        return 1

    return contar_pacientes_hoja(raiz.izq) + contar_pacientes_hoja(raiz.der)

def agregar_paciente(raiz):
    print("\n=== Agregar nuevo paciente ===")

    try:
        dni = int(input("Ingrese DNI: "))
    except ValueError:
        print("DNI inválido.")
        return raiz

    nombre = input("Ingrese nombre: ").strip()

    try:
        prioridad = int(input("Ingrese prioridad (1=baja, 2=media, 3=alta): "))
        if prioridad not in (1, 2, 3):
            print("Prioridad inválida.")
            return raiz
    except ValueError:
        print("Prioridad inválida.")
        return raiz

    nuevo = NodoPaciente(dni, nombre, prioridad)

    raiz = insertar_paciente(raiz, nuevo)

    with open("pacientes.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{dni};{nombre};{prioridad}")

    print("Paciente agregado y archivo actualizado correctamente.")
    return raiz



# =======================
# MENÚ Y PROGRAMA PRINCIPAL
# =======================


def mostrar_menu():
    print("\n=== Menú - Gestión de pacientes ===")
    print("1. Mostrar contenido original de pacientes.txt")
    print("2. Buscar paciente por DNI")
    print("3. Listar pacientes ordenados por DNI (inorden)")
    print("4. Generar reporte de prioridad alta en archivo")
    print("5. Mostrar cantidad de pacientes hoja en el árbol")
    print("6. Agregar nuevo paciente")
    print("0. Salir")


def main():
    ruta_pacientes = "pacientes.txt"
    raiz = cargar_pacientes_desde_archivo(ruta_pacientes)

    if raiz is None:
        print("No se pudo cargar el árbol de pacientes.")
    else:
        print("Árbol de pacientes cargado desde pacientes.txt")

    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            print("\nListado de pacientes desde el archivo (formato original):")
            try:
                with open(ruta_pacientes, "r", encoding="utf-8") as f:
                    for linea in f:
                        linea = linea.strip()
                        if linea:
                            print(linea)
            except FileNotFoundError:
                print(f"No se pudo abrir el archivo {ruta_pacientes}")


        elif opcion == "2":
            dni = int(input("Ingrese el DNI a buscar: "))
            paciente = buscar_paciente(raiz, dni)

            if paciente:
                print(f"Paciente encontrado:")
                print(f"DNI: {paciente.dni}")
                print(f"Nombre: {paciente.nombre}")
                print(f"Prioridad: {paciente.prioridad}")
            else:
                print("No existe un paciente con ese DNI.")

        elif opcion == "3":
            print("\nPacientes ordenados por DNI:")
            mostrar_pacientes_inorden(raiz)

        elif opcion == "4":
            prioridad_min = int(input("Ingrese prioridad mínima (1-3): "))
            generar_reporte_prioridad_alta(raiz, "reporte_prioridad.txt", prioridad_min)
            print("Reporte generado en 'reporte_prioridad.txt'")

        elif opcion == "5":
            hojas = contar_pacientes_hoja(raiz)
            print(f"Cantidad de pacientes hoja: {hojas}")


        elif opcion == "6":
            raiz = agregar_paciente(raiz)

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
