num1 = int(input("Dime un número entre 0 y 9999: "))

alReves = 0

while num1 != 0:
   digito = num1 % 10
   alReves = alReves * 10 + digito
   num1 //= 10

print(alReves)