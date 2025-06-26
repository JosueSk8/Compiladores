
from os import system


colores = [
    "\033[91m",  # Rojo
    "\033[92m",  # Verde
    "\033[93m",  # Amarillo
    "\033[94m",  # Azul
    "\033[95m",  # Magenta
    "\033[96m",  # Cian
    "\033[97m",  # Blanco brillante
    "\033[90m",  # Gris
    "\033[38;5;208m",  # Naranja
    "\033[38;5;226m",  # Amarillo neón
    "\033[38;5;51m",   # Azul celeste
    "\033[38;5;202m",  # Naranja oscuro
    "\033[38;5;118m",  # Verde fosforescente
    "\033[38;5;201m",  # Rosa fuerte
    "\033[38;5;39m",   # Azul eléctrico
    "\033[38;5;160m",  # Rojo fuego
    "\033[38;5;127m",  # Magenta claro
    "\033[38;5;33m",   # Azul petróleo
    "\033[38;5;82m",   # Verde menta
    "\033[38;5;225m"   # Lavanda
]

reset = "\033[0m"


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
            print("\nSeleccione un ID \n\n")
            rango = range(len(lista))
            print("")
            for i in rango:
                print(f"\t[{i}] .- {lista[i].getID()}")

            entrada = input("\n>>Presione Enter para cancelar ")

            if entrada.strip() == "":  # Si se presiona Enter sin escribir nada
                system("color 4")
                print("\n\tSelección cancelada por el usuario.\n")
                system("pause")
                system("cls")
                return None  # O puedes retornar un valor especial

            try:
                indice = int(entrada)
            except ValueError:
                system("color 4")
                print("\n\tError de entrada, digite un valor entero\n")
                system("pause")
                system("cls")
                continue

            if indice in rango:
                return func(lista, indice)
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

def seleccionar_gramatica(lista):
    """
    Muestra los IDs de gramáticas disponibles y permite seleccionar una.
    Retorna el diccionario completo de la gramática seleccionada,
    o None si el usuario presiona Enter sin ingresar nada.
    """
    while True:
        os.system("color 2")
        print("\n\tSeleccione el id\n")
        for i, gramatica in enumerate(lista):
            print(f"\t[{i}] .- {gramatica['id']}")

        entrada = input("\n>>Presione Enter para cancelar ")

        if entrada.strip() == "":  # Si se presiona Enter sin escribir nada
                system("color 4")
                print("\n\tSelección cancelada por el usuario.\n")
                system("pause")
                system("cls")
                return None  # O puedes retornar un valor especial

        try:
            indice = int(entrada)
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
    print("\n\t\tGramatica: \n\t")
    for no_terminal, producciones in gramatica_dict.items():
        producciones_str = [" ".join(p) for p in producciones]
        linea = f"{no_terminal} -> {' | '.join(producciones_str)}"
        print(f"\t{linea}")
    print("\n")


def SimbolosTerminales_noTerminales(gramatica,terminales,no_terminales):

    for reglas in gramatica.values():
        for produccion in reglas:
            for simbolo in produccion:
                if simbolo not in no_terminales and simbolo != 'ε':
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
    print("\n")

def filtrar_tokens_relevantes(tokens, terminales, token_fin=0):
    return [t for t in tokens if t in terminales or t == token_fin]
