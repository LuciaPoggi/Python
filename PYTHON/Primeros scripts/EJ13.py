try:
    nota = int(input('Introduzca su nota del 0 al 10: '))

    match nota:
        case 0 | 1 | 2 | 3 | 4 :
            print("Su nota es insuficiente")
        case 5:
            print("Suficiente")
        case 6:
            print("Bien")
        case 7:
            print("Notable")
        case 8 | 9 | 10 :
            print("Sobresaliente")
        case default:
            print("Nota no valida")

except ValueError:
    print("Valor no valido")
