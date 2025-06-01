
from os import system

def verificarLongitud(n,lista):

    if len(lista) >= n:
        return True
    else:
        return False


#reutilizacion de codigo para 2 funciones
def seleccion_decorador(func):
    def wrapper(lista):
        while True:
            system("color 2")
            print("\n\tSeleccione el id\n\n ")
            rango = range(len(lista))
            for i in rango:
                print(f"\t[{i}] .- {lista[i].getID()}")

            try:
                indice = int(input("\n>> "))
            except ValueError:
                system("color 4")
                print("\n\tError de entrada, digite un valor entero\n")
                system("pause")
                system("cls")
                continue

            if indice in rango:
                return func(lista, indice)  # Llamamos a la función original pasando el índice
            else:
                system("color 4")
                print("\n\tNo existe el elemento seleccionado\n")
                system("pause")
                system("cls")
    return wrapper

@seleccion_decorador
def Seleccionar(lista, indice):
    return lista[indice]  # Devuelve el elemento sin eliminarlo

@seleccion_decorador
def getAFN(lista, indice):
    return lista.pop(indice)  # Elimina y devuelve el elemento
