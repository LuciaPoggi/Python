 #Invertir diccionario (Intermedio). Dado un diccionario con valores únicos, genera otro
#diccionario que invierta claves y valores. Después, repite el ejercicio cuando existen valores
#repetidos: en ese caso, el nuevo diccionario debe mapear cada valor a una lista de claves.



diccionario = {"a":1, "b":2, "c":3, "d":4, "e":1, "f":2, "g":3, "h":4, "i":1}

diccionarioInvertido = {}

for clave in diccionario:
        valor = diccionario[clave]
        if valor in diccionarioInvertido:
            diccionarioInvertido[valor].append(clave)
        else:
            diccionarioInvertido[valor] = [clave]


print(diccionarioInvertido)



