lista1 = [2,5,5,2]

def es_palidroma(lista1):
    invertida = lista1[::-1]
    if invertida == lista1:
        return True
    else:
        return False

print(es_palidroma(lista1))
