lista1 = [1, 2, 3, 4, 5]
lista2 = [4, 5, 6, 7]

diferencia = list(set(lista1) - set(lista2))
diferencia1 = list(set(lista2) - set(lista1))
print(diferencia)
print(diferencia1)
#El set convierte la lista en un conjunto sin duplicado
# - encuentra elementos diferentes
#list(..) los convierte de nuevo en una lista

