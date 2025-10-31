from gettext import textdomain


def contadorPalabras(texto):
        palabras = texto.lower().replace(",", "").replace(".", "").split()

        frecuencias = {}
        for palabra in palabras:
            if palabra in frecuencias:
                frecuencias[palabra] += 1
            else:
                frecuencias[palabra] = 1


                #Otra forma usando get()
                #for palabra in palabras:
                        #frecuencias[palabra] = frecuencias.get(palabra,0)+1
        return frecuencias


#probando
texto = "La vida misma es sencilla, los complicados somos nosotros. Debemos aprender a vivirla, es hermosa y muy sabia. Solo nosotros podemos apreciarla, valorarla y cuidarla."
frecuencias = contadorPalabras(texto)
print(frecuencias)