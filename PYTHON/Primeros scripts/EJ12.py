num1 = int(input("Dime un número y te dire si es capicúa: "))

invertido = 0

original = num1

while num1 != 0:
    digito = num1 % 10
    invertido = invertido * 10 + digito
    num1 //= 10

if original == invertido:
        print("El número es capicúa")
else:
        print("El numero no es capicúa")