lista1 = [1, 2, 3, 4, 5]

def rotar_derecha(lista1, n):
    if not lista1:
        return lista1
    n = n % len(lista1)
    return lista1[-n:] + lista1[:-n]


print(rotar_derecha(lista1, 3))
print(rotar_derecha(lista1, 2))