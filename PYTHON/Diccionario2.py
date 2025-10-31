def incrementar_conteo(diccionario, clave):
                                         # el setdefault usarlo si la clave no existe,
                                         # para inicializarla a 0
    diccionario.setdefault(clave, 0)

    diccionario[clave] = diccionario.get(clave) + 1  #el get usarlo para incrementar el valor


conteo = {}
incrementar_conteo(conteo, "manzanas")
incrementar_conteo(conteo, "manzanas")
incrementar_conteo(conteo, "naranjas")
incrementar_conteo(conteo, "uvas")
incrementar_conteo(conteo, "peras")
incrementar_conteo(conteo, "peras")


print(conteo)

