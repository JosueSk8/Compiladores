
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
import os
import json

def seleccionar_gramatica(lista):
    """
    Muestra los IDs de gramáticas disponibles y permite seleccionar una.
    Retorna el diccionario completo de la gramática seleccionada.
    """
    while True:
        os.system("color 2")
        print("\n\tSeleccione el id\n")
        for i, gramatica in enumerate(lista):
            print(f"\t[{i}] .- {gramatica['id']}")

        try:
            indice = int(input("\n>> "))
        except ValueError:
            os.system("color 4")
            print("\n\tError de entrada, digite un valor entero\n")
            os.system("pause")
            os.system("cls")
            continue

        if 0 <= indice < len(lista):
            return lista[indice]
        else:
            os.system("color 4")
            print("\n\tNo existe el elemento seleccionado\n")
            os.system("pause")
            os.system("cls")


def imprimir_gramatica(gramatica_dict):
    """
    Imprime una gramática formateada limpiamente.
    Ejemplo:
    E -> T Ep
    Ep -> OR T Ep | ε
    """
    print("\n\tGramatica: \n\t")
    for no_terminal, producciones in gramatica_dict.items():
        producciones_str = [" ".join(p) for p in producciones]
        linea = f"{no_terminal} -> {' | '.join(producciones_str)}"
        print(linea)


def SimbolosTerminales_noTerminales(gramatica,terminales,no_terminales):

    for reglas in gramatica.values():
        for produccion in reglas:
            for simbolo in produccion:
                if simbolo not in no_terminales and simbolo != 'epsilon':
                    terminales.add(simbolo)

    # Impresión de tablas
    print("\n\n")
    print("=" * 45)
    print("|  Símbolo   |     Tipo         |")
    print("-" * 45)
    for nt in sorted(no_terminales):
        print(f"| {nt:<11} | {'No Terminal':<15} |")
    print("=" * 45)
    for t in sorted(terminales):
        print(f"| {t:<11} | {'Terminal':<15} |")
    print("=" * 45)

