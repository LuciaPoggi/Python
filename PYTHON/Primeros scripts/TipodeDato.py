# num1 = int(input("Ingresa el primero número: "))
# num2 = int(input("Ingresa el segundo número: "))
#
# print(num1 + num2)
# print(num1 - num2)
# print(num1 * num2)
# print(num1 / num2)
# print(num1 // num2)
# print(num1 % num2)
# print(num1 ** num2)
#
#
# numero = input("Ingresa un numero: ")
# palabra = input("Ingresa una palabra: ")
#
# print("Tipo de 'numero': ", type(numero))
# print("Tipo de 'palabra': ", type(palabra))
#
# numero_entero = int(numero)
# numero_como_texto = str(numero_entero)
#
# longitud_palabra = len(palabra)
#
# print("Numero como texto: ", numero_como_texto, "de tipo ", type(numero_como_texto))
# print("La palabra tiene: ", longitud_palabra, "letras.")
#
#
# edad = int(input("Ingresa tu edad: "))
#
# if edad < 18:
#     print("No puedes ingresar, eres menor de edad.")
# else:
#     print("Puedes ingresar. Eres mayor de edad.")
#
#
# num3 = int(input("Ingresa un numero: "))
# num4 = int(input("Ingresa un numero: "))
# num5 = int(input("Ingresa un numero: "))
#
# print("Te dire cual es mayor... ")
#
# if num3 < num4 and num4 > num5:
#     print(f"El numero {num4} es el mayor.")
# elif num4 <num3 and num3 > num4:
#     print(f"El numero {num3} es el mayor.")
# else:
#     print(f"El numero {num5} es el mayor.")
#
#
# if num3 > num4 and num3 > num5 and num4 > num5:
#     print(f"El {num5} es el menor.")
# elif num5 > num3 and num5 > num4 and num3 > num4:
#     print(f"El {num4} es el menor.")
# else:
#     print(f"El numero {num3} es el menor.")

# num6 = int(input("Ingresa un numero: "))
# contador = 0
# multiplo = 0
#
# for i in range(0, 11):
#     numNuevo = num6 * multiplo
#     print(f"{num6} x {contador}= {numNuevo}")
#     multiplo+= 1
#     contador+= 1
#
#
# contador1 = 10
# while contador1 > 0:
#     print(contador1)
#     contador1 -= 1
#
# print("Despegue")

lista1 = []

# for elementos in range (1,6):
#     elementos = input("Dime cinco productos para la compra y te armare la lista: ")
#     lista1.append(elementos)
#
#
# print(lista1)

# while True:
#     entrada = str(input("Ingrese notas y escriba 'fin' para terminar: ")).lower()
#     if entrada == 'fin':
#         break
#
#     nota = float(entrada)
#     lista1.append(nota)
#
# promedio = sum(lista1) / len(lista1)
# print(f"El promedio es: {promedio}")

try:
    while True:
        print("Menu:")
        input("1. Calcular area de figuras.")
        input("2. Mostrar lista de tareas pendientes.")
        input("3. Convertir temperatura de Celsius a Fahrenheit.")
        input("4. Salir")

        match():
            case 1:
                base = int(input("Dime la base: "))
                altura = int(input("Dime la altura: "))
                print("El area es: ", (base * altura) / 2)
            case 2:




except ValueError:
    print("Valor invalido")