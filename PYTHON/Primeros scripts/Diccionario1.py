#Perfil básico (Básico). Crea un diccionario con los campos 'nombre', 'edad' y 'ciudad'.
#Muestra el valor de 'nombre', actualiza 'edad' sumando 1 y elimina la clave 'ciudad'.

diccionario = {
             "nombre":input("Nombre: "),
             "edad": int(input("Edad: ")),
             "ciudad":"Cañuelas"
        }
diccionario.pop("ciudad")

print(f"El nombre es: {diccionario.get('nombre')}")
print(f"El edad es: {diccionario.get('edad') + 1 }")
print(f"El ciudad es: {diccionario.get('ciudad')}")

