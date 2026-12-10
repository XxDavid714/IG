# Ejercicio Integrador Final
# Sistema de Gestión Académica

nombres = []
notas = []


def registrar_estudiante():
    print("\nREGISTRAR ESTUDIANTE")

    while True:
        nombre = input("Ingrese el nombre del estudiante: ").strip()

        if nombre != "":
            break

        print("Error: el nombre no puede estar vacío.")

    while True:
        try:
            nota = float(input("Ingrese la nota del estudiante (0 a 100): "))

            if 0 <= nota <= 100:
                break

            print("Error: la nota debe estar entre 0 y 100.")

        except ValueError:
            print("Error: debe ingresar un valor numérico.")

    nombres.append(nombre)
    notas.append(nota)

    print("Estudiante registrado correctamente.")


def mostrar_estudiantes():
    print("\nLISTA DE ESTUDIANTES")

    if len(nombres) == 0:
        print("No hay estudiantes registrados.")
        return

    for i in range(len(nombres)):
        estado = "Aprobado" if notas[i] >= 60 else "Reprobado"
        print(f"{i + 1}. {nombres[i]} - Nota: {notas[i]:.2f} - {estado}")


def calcular_promedio():
    acumulador = 0

    for nota in notas:
        acumulador += nota

    return acumulador / len(notas)


def obtener_nota_mayor():
    posicion_mayor = 0

    for i in range(1, len(notas)):
        if notas[i] > notas[posicion_mayor]:
            posicion_mayor = i

    return posicion_mayor


def obtener_nota_menor():
    posicion_menor = 0

    for i in range(1, len(notas)):
        if notas[i] < notas[posicion_menor]:
            posicion_menor = i

    return posicion_menor


def mostrar_estadisticas():
    print("\nESTADÍSTICAS GENERALES")

    if len(nombres) == 0:
        print("No hay estudiantes registrados.")
        return

    promedio = calcular_promedio()
    posicion_mayor = obtener_nota_mayor()
    posicion_menor = obtener_nota_menor()

    aprobados = 0
    reprobados = 0

    for nota in notas:
        if nota >= 60:
            aprobados += 1
        else:
            reprobados += 1

    print(f"Cantidad de estudiantes: {len(nombres)}")
    print(f"Promedio general: {promedio:.2f}")
    print(
        f"Nota más alta: {nombres[posicion_mayor]} "
        f"con {notas[posicion_mayor]:.2f}"
    )
    print(
        f"Nota más baja: {nombres[posicion_menor]} "
        f"con {notas[posicion_menor]:.2f}"
    )
    print(f"Cantidad de aprobados: {aprobados}")
    print(f"Cantidad de reprobados: {reprobados}")


def buscar_estudiante():
    print("\nBUSCAR ESTUDIANTE")

    if len(nombres) == 0:
        print("No hay estudiantes registrados.")
        return

    nombre_buscado = input("Ingrese el nombre que desea buscar: ").strip().lower()
    encontrado = False

    for i in range(len(nombres)):
        if nombres[i].lower() == nombre_buscado:
            estado = "Aprobado" if notas[i] >= 60 else "Reprobado"
            print(f"Nombre: {nombres[i]}")
            print(f"Nota: {notas[i]:.2f}")
            print(f"Estado: {estado}")
            encontrado = True

    if not encontrado:
        print("El estudiante no se encuentra registrado.")


def mostrar_aprobados_reprobados():
    print("\nAPROBADOS Y REPROBADOS")

    if len(nombres) == 0:
        print("No hay estudiantes registrados.")
        return

    print("\nEstudiantes aprobados:")
    hay_aprobados = False

    for i in range(len(nombres)):
        if notas[i] >= 60:
            print(f"- {nombres[i]}: {notas[i]:.2f}")
            hay_aprobados = True

    if not hay_aprobados:
        print("No hay estudiantes aprobados.")

    print("\nEstudiantes reprobados:")
    hay_reprobados = False

    for i in range(len(nombres)):
        if notas[i] < 60:
            print(f"- {nombres[i]}: {notas[i]:.2f}")
            hay_reprobados = True

    if not hay_reprobados:
        print("No hay estudiantes reprobados.")


def mostrar_menu():
    print("\nSISTEMA DE GESTIÓN ACADÉMICA")
    print("1. Registrar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Mostrar estadísticas generales")
    print("4. Buscar estudiante por nombre")
    print("5. Mostrar aprobados y reprobados")
    print("6. Salir")


while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_estudiante()

    elif opcion == "2":
        mostrar_estudiantes()

    elif opcion == "3":
        mostrar_estadisticas()

    elif opcion == "4":
        buscar_estudiante()

    elif opcion == "5":
        mostrar_aprobados_reprobados()

    elif opcion == "6":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida. Intente nuevamente.")
