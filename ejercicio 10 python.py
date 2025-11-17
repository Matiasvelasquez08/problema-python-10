# Programa de registro de estudiantes deportistas de la Universidad UNAD
# Registro de 100 estudiantes en 3 selecciones

def llenar_matriz(numero_estudiantes):
    """Lee los datos de los estudiantes y llena una matriz."""
    selecciones = {
        1015: "Fútbol",
        1030: "Basketball",
        1045: "Ciclismo"
    }

    matriz_estudiantes = []

    print("\n" + "=" * 80)
    print("           INGRESO DE DATOS DE ESTUDIANTES DEPORTISTAS")
    print("=" * 80)
    print("\nSelecciones disponibles:")
    print("  1015 - Fútbol")
    print("  1030 - Basketball")
    print("  1045 - Ciclismo")
    print("\nSexo:")
    print("  1 - Mujer")
    print("  2 - Hombre")
    print("=" * 80)

    for i in range(numero_estudiantes):
        print(f"\n--- ESTUDIANTE {i + 1} ---")

        while True:
            try:
                cedula_str = input("Ingrese la cédula del estudiante: ").strip()
                cedula = int(cedula_str)
                if cedula > 0:
                    break
                else:
                    print("Error: La cédula debe ser un número positivo.")
            except ValueError:
                print("Error: Por favor ingrese un número válido.")

        while True:
            try:
                sexo_str = input("Ingrese el sexo (1=Mujer, 2=Hombre): ").strip()
                sexo = int(sexo_str)
                if sexo in [1, 2]:
                    sexo_nombre = "Mujer" if sexo == 1 else "Hombre"
                    break
                else:
                    print("Error: Ingrese 1 para Mujer o 2 para Hombre.")
            except ValueError:
                print("Error: Por favor ingrese un número válido.")

        while True:
            try:
                edad_str = input("Ingrese la edad del estudiante: ").strip()
                edad = int(edad_str)
                if edad > 0:
                    break
                else:
                    print("Error: La edad debe ser un número positivo.")
            except ValueError:
                print("Error: Por favor ingrese un número válido.")

        while True:
            try:
                codigo_str = input("Ingrese el código de la selección (1015, 1030, 1045): ").strip()
                codigo = int(codigo_str)
                if codigo in [1015, 1030, 1045]:
                    seleccion_nombre = selecciones[codigo]
                    break
                else:
                    print("Error: Ingrese un código válido (1015, 1030 o 1045).")
            except ValueError:
                print("Error: Por favor ingrese un número válido.")

        estudiante = {
            'cedula': cedula,
            'sexo': sexo,
            'sexo_nombre': sexo_nombre,
            'edad': edad,
            'codigo_seleccion': codigo,
            'seleccion_nombre': seleccion_nombre
        }
        matriz_estudiantes.append(estudiante)

    return matriz_estudiantes


def mostrar_matriz(matriz):
    """Muestra la matriz de estudiantes de forma organizada."""
    print("\n" + "=" * 100)
    print("           REGISTRO DE ESTUDIANTES DEPORTISTAS - UNIVERSIDAD UNAD")
    print("=" * 100)
    print(f"{'#':<4} {'Cédula':<12} {'Sexo':<10} {'Edad':<6} {'Código Sel.':<12} {'Selección':<15}")
    print("-" * 100)

    for idx, estudiante in enumerate(matriz, 1):
        print(f"{idx:<4} {estudiante['cedula']:<12} {estudiante['sexo_nombre']:<10} "
              f"{estudiante['edad']:<6} {estudiante['codigo_seleccion']:<12} {estudiante['seleccion_nombre']:<15}")

    print("=" * 100)


def calcular_porcentaje_sexo(matriz):
    """Calcula el porcentaje de hombres y mujeres."""
    total_estudiantes = len(matriz)

    if total_estudiantes == 0:
        print("Error: No hay estudiantes en la matriz.")
        return

    contador_mujeres = sum(1 for est in matriz if est['sexo'] == 1)
    contador_hombres = sum(1 for est in matriz if est['sexo'] == 2)

    porcentaje_mujeres = (contador_mujeres / total_estudiantes) * 100
    porcentaje_hombres = (contador_hombres / total_estudiantes) * 100

    print("\n" + "=" * 60)
    print("      PORCENTAJE DE HOMBRES Y MUJERES")
    print("=" * 60)
    print(f"Total de estudiantes: {total_estudiantes}")
    print(f"\nMujeres:")
    print(f"  Cantidad: {contador_mujeres}")
    print(f"  Porcentaje: {porcentaje_mujeres:.2f}%")
    print(f"\nHombres:")
    print(f"  Cantidad: {contador_hombres}")
    print(f"  Porcentaje: {porcentaje_hombres:.2f}%")
    print("=" * 60)


def contar_deportistas_por_seleccion(matriz):
    """Cuenta el número de deportistas por cada selección."""
    selecciones = {
        1015: "Fútbol",
        1030: "Basketball",
        1045: "Ciclismo"
    }

    contador = {
        1015: 0,
        1030: 0,
        1045: 0
    }

    for estudiante in matriz:
        contador[estudiante['codigo_seleccion']] += 1

    print("\n" + "=" * 60)
    print("      NÚMERO DE DEPORTISTAS POR SELECCIÓN")
    print("=" * 60)

    for codigo, nombre in selecciones.items():
        cantidad = contador[codigo]
        porcentaje = (cantidad / len(matriz)) * 100 if matriz else 0
        print(f"{nombre} ({codigo}): {cantidad} deportistas ({porcentaje:.2f}%)")

    print("=" * 60)


def menu_principal(matriz):
    """Menú principal para mostrar reportes."""
    while True:
        print("\n" + "=" * 60)
        print("           MENÚ DE REPORTES")
        print("=" * 60)
        print("1. Mostrar todos los estudiantes")
        print("2. Ver porcentaje de hombres y mujeres")
        print("3. Ver cantidad de deportistas por selección")
        print("4. Salir")
        print("=" * 60)

        opcion = input("¿Cuál es su opción? ").strip()

        if opcion == '1':
            mostrar_matriz(matriz)
        elif opcion == '2':
            calcular_porcentaje_sexo(matriz)
        elif opcion == '3':
            contar_deportistas_por_seleccion(matriz)
        elif opcion == '4':
            print("\n¡Gracias por usar el sistema de UNAD!")
            break
        else:
            print("Error: Ingrese una opción válida (1, 2, 3 o 4).")


def main():
    """Función principal del programa."""
    print("\n" + "=" * 60)
    print("    SISTEMA DE REGISTRO - ESTUDIANTES DEPORTISTAS UNAD")
    print("=" * 60)

    while True:
        print("\n¿Desea ingresar datos de estudiantes?")
        print("1. Ingresar nuevos datos")
        print("2. Salir sin ingresar datos")

        opcion = input("¿Cuál es su opción? ").strip()

        if opcion == '1':
            while True:
                try:
                    cantidad_str = input("¿Cuántos estudiantes desea registrar? (máximo 100): ").strip()
                    cantidad = int(cantidad_str)

                    if 1 <= cantidad <= 100:
                        break
                    else:
                        print("Error: Ingrese un número entre 1 y 100.")
                except ValueError:
                    print("Error: Por favor ingrese un número válido.")

            matriz = llenar_matriz(cantidad)
            menu_principal(matriz)
            break
        elif opcion == '2':
            print("\n¡Gracias por usar el sistema de UNAD!")
            break
        else:
            print("Error: Ingrese una opción válida (1 o 2).")


if __name__ == "__main__":
    main()
