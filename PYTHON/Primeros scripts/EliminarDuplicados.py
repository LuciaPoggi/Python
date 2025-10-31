lista = [1,3,4,2,4,2,1,2,3,4,5,1]
sin_duplicados = []

for elemento in lista:
    if elemento not in sin_duplicados:
        sin_duplicados.append(elemento)

print(sin_duplicados)
