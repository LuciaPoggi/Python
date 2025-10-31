def piramide(n, relleno=True):
    for i in range(1, n + 1):
        espacios = n - i
        if relleno or i == 1 or i == n:
            print(" " * espacios + "*" * (2 * i - 1))
        else:
            print(" " * espacios + "*" + " " * (2 * i - 3) + "*")


def rombo(n, relleno=True):
    # Parte superior
    for i in range(1, n + 1):
        espacios = n - i
        if relleno or i == 1:
            print(" " * espacios + "*" * (2 * i - 1))
        else:
            print(" " * espacios + "*" + " " * (2 * i - 3) + "*")
    # Parte inferior
    for i in range(n - 1, 0, -1):
        espacios = n - i
        if relleno or i == 1:
            print(" " * espacios + "*" * (2 * i - 1))
        else:
            print(" " * espacios + "*" + " " * (2 * i - 3) + "*")


def cuadrado(n, relleno=True):
    for i in range(1, n + 1):
        if relleno or i == 1 or i == n:
            print("*" * n)
        else:
            print("*" + " " * (n - 2) + "*")


def arbol(n, relleno=True):
    # Dibujar la pirámide del árbol
    piramide(n, relleno)
    # Dibujar el tronco
    altura_tronco = n // 3 or 1  # mínimo 1
    ancho_tronco = n // 3 if n // 3 % 2 == 1 else n // 3 + 1  # que sea impar
    espacios = n - ancho_tronco // 2 - 1
    for _ in range(altura_tronco):
        print(" " * espacios + "*" * ancho_tronco)


def menu():
    while True:
        print("\n---- DIBUJOS CON ASTERISCOS ----")
        print("1. Triangulo")
        print("2. Rombo")
        print("3. Cuadrado")
        print("4. Árbol")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "5":
            print("Saliendo...")
            break

        if opcion not in ["1", "2", "3", "4"]:
            print("El valor ingresado no es válido")
            continue

        try:
            n = int(input("Introduce el tamaño (entero y positivo): "))
            if n <= 0:
                print("El tamaño debe ser mayor a 0")
                continue
        except ValueError:
            print("El valor ingresado no es válido")
            continue

        tipo = input("¿Quieres la figura rellena? (S/N): ").strip().lower()
        relleno = tipo == "s"

        print()
        if opcion == "1":
            piramide(n, relleno)
        elif opcion == "2":
            rombo(n, relleno)
        elif opcion == "3":
            cuadrado(n, relleno)
        elif opcion == "4":
            arbol(n, relleno)



if __name__ == "__main__":
    menu()
