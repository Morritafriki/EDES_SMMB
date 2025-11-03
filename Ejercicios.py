def pintaMenu():
    print("1. CONVERSION DE TEMPERATURA")
    print("2. TABLA DE MULTIPLICAR")
    print("3. PARA SALIR")

def CelaFah(valor):
    return valor * 9/5 + 32

def Multiplicar(valor):
    print("Tabla de multiplicar del 1 al 10 de", valor, ":")
    for i in range(1, 11):
        print(valor,"x", i, "=", valor*i)

#PROGRAMA PRINCIPAL
if __name__ == "__main__":
    opcion=-1
    while opcion!= 3:
        pintaMenu()
        opcion=int(input("Introduce una opción (3 para salir): "))

        match opcion:
            case 1:
                valor = int(input("Introduce una temperatura en ºC: "))
                print("La temperatura en Fahrenheit es: ", CelaFah(valor))
            case 2:
                valor=int(input("Introduce un número: "))
                Multiplicar(valor)
            case 3:
                print("Hasta luego...")
            case _:
                print("OPCION NO VALIDA")
