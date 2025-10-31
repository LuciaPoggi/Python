import math
from token import STRING


#Convercion de temperatura
#Celsius a Kelvin
#Celsius a Fahrenheit
#Kelvin a Celsius
#Kelvin a Fahrenheit
#Fahrenheit a Celsius
#Fahrenheit a kelvin
#Salir.


def menu():
   print("CONVERSOR DE TEMPERATURA")
   print("1: Celsius a Kelvin")
   print("2: Celsius a Fahrenheit")
   print("3: Kelvin a Celsius")
   print("4: Kelvin a Fahrenheit")
   print("5: Fahrenheit a Celsius")
   print("6: Fahrenheit a Kelvin")
   print("7: Salir")
   opcion = int(input("Selecciona un número: "))
   return opcion

def CelKel():
   temp = float(input("Introduce la temperatura en Celsius para pasar a Kelvin: "))
   cel_Kel = round(temp + 273.15)
   print("La temperatura es: " , cel_Kel)




def celFar():
       cel = float(input("Introduce la temperatura en celsius para convertir a Fahrenheit: "))
       faren = round((cel * 1.8) + 32)
       print("La temperatura en Kelvin es: ",faren)


def KelvinCel():
   kelvin = float(input("Ingresa la temperatura en Kelvin para convertir a Celsius: "))
   celsius = round(kelvin - 273.15)
   print("La temperatura en Celsius es:",celsius)


def KelvinFar():
   kel = float(input("Ingresa la temperatura en Kelvin para convertir a Fahrenheit: "))
   faren2 = round(((kel + 32) / 1.8) - 273.15)
   print("La temperatura en Fahrenheit es: ",faren2)



def FarCel():
   cel = float(input("Ingresa la temperatura en Fahrenheit para convertir a Celsius: "))
   faren1 = round((cel - 32) / 1.8)
   print("La temperatura en Celsius es: ",faren1)


def FarKel ():
    far = float(input("Ingresa la temperatura en Fahrenheit para convertir a Kelvin: "))
    fahreKel = round((far - 32) / 1.8 + 273.15)
    print("La temperatura en Kelvin es: ",fahreKel)











while True:
    opcion = menu()
    match opcion:
        case 1: CelKel()
        case 2: celFar()
        case 3: KelvinCel()
        case 4: KelvinFar()
        case 5: FarCel()
        case 6: FarKel()
        case 7:
            print("Saliendo")
            break
        case _:
            print("Opcion no valida, intenta de nuevo.")
