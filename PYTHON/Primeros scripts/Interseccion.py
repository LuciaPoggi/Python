lista1 = [1, 2, 3, 4, 5]
lista2 = [4, 5, 6, 7, 8]

interseccion = list(set(lista1) & set(lista2))
print(interseccion)
#El set convierte la lista en un conjunto sin duplicado
#& encuentra elementos comunes
#list(..) los convierte de nuevo en una lista