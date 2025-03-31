from Build_Afn import *
from os import system
from Expresion_regular import *
import tkinter as tk


#Frontend
AFNS = [] #lista de los AFN's

titulo = f"""
\033[38;5;196m╔{'═' * 70}╗
\033[38;5;196m║\033[0m
\033[38;5;196m║\033[0m    \033[38;5;196m████████╗██╗  ██╗ \033[38;5;208m██████╗ ███╗   ███╗███████╗ \033[38;5;21m██████╗ ███╗   ██╗    \033[38;5;196m║
\033[38;5;196m║\033[0m    \033[38;5;196m╚══██╔══╝██║  ██║\033[38;5;208m██╔═══██╗████╗ ████║██╔════╝\033[38;5;21m██╔═══██╗████╗  ██║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m██║   ███████║\033[38;5;208m██║   ██║██╔████╔██║███████╗\033[38;5;21m██║   ██║██╔██╗ ██║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m██║   ██╔══██║\033[38;5;208m██║   ██║██║╚██╔╝██║╚════██║\033[38;5;21m██║   ██║██║╚██╗██║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m██║   ██║  ██║\033[38;5;208m╚██████╔╝██║ ╚═╝ ██║███████║\033[38;5;21m╚██████╔╝██║ ╚████║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m╚═╝   ╚═╝  ╚═╝ \033[38;5;208m╚═════╝ ╚═╝     ╚═╝╚══════╝\033[38;5;21m ╚═════╝ ╚═╝  ╚═══╝    \033[38;5;196m║
\033[38;5;196m║\033[0m                                                    
\033[38;5;196m║\033[0m               \033[38;5;21m<\033[38;5;208mJosue_Sk8\033[38;5;21m>               \033[38;5;196m║
\033[38;5;196m╚{'═' * 70}╝
\033[0m
"""

menu_opciones = """
        \033[38;5;208m[\033[97m1\033[38;5;208m] \033[97mCrear AFN Basico
        \033[38;5;208m[\033[97m2\033[38;5;208m] \033[97mUnir 2 AFN's
        \033[38;5;208m[\033[97m3\033[38;5;208m] \033[97mConcatenar 2 AFN´s
        \033[38;5;208m[\033[97m4\033[38;5;208m] \033[97mCerradura + de un AFN
        \033[38;5;208m[\033[97m5\033[38;5;208m] \033[97mCerradura * de un AFN
        \033[38;5;208m[\033[97m6\033[38;5;208m] \033[97mOperador ?
        \033[38;5;208m[\033[97m7\033[38;5;208m] \033[97mCrear AFN Por expresion Regular
        \033[38;5;208m[\033[97m8\033[38;5;208m] \033[97mLeer una cadena de una AFN
        \033[38;5;208m[\033[97m9\033[38;5;208m] \033[97mMostrar  diagrama del AFN 
        \033[38;5;208m[\033[97m0\033[38;5;208m] \033[97mRegresar al menu principal """

def menuThomson():

    while True:
        system("color 2")

        print(titulo)
        print(menu_opciones)

        try:
            opcion = int(input("\n\n>> "))

        except ValueError:
            system("color 4")
            print("\n\tError de entrada digite un valor entero\n")
            system("pause")
            system("cls")
            continue

        match opcion:
            case 1:
                try:
                    crear_AFN_Basico_1()
                except IndexError:
                    system("color 4")
                    print("\n\tNo se permite la entrada de una cadena vacia\n")
                    system("pause")
                    system("cls")
                    continue
            case 2:
                unir_2_AFNS_2()
            case 3:
                concatenar_2_AFN_3()
            case 4:
                cerradura_mas()
            case 5:
                cerradura_kleen()

            case 6:
                operador_pregunta()

            case 7:
                try:
                    crear_AFN_desde_ER()
                except IndexError:
                    system("color 4")
                    print("\n\tExpresion invalida\n")
                    system("pause")
                    system("cls")
            case 8:
                leer_cadena_afn()
            case 9:
                 mostrarAFN()
            case 0:
                system("color 4")
                print("\n\tRegresando al menu principal\n")
                system("pause")
                system("cls")
                break
            case _:
                system("color 4")
                print("\n\tOpcion invalida, vuelva a introducir una opcion\n\n")
                system("pause")
                system("cls")

def crear_AFN_Basico_1():

    simbolo = input("Digite el simbolo de transicion: ")

    afn = crear_Afn(simbolo[0])
    afn.tipo = "BASICO"
    afn.operandos = [simbolo[0]]
    AFNS.append(afn)
    #afn.generar_diagrama("afn basico")
    print("\t\nNuevo AFN creado\n")
    print(f"\t\nAlfabeto : {afn.alfabeto}\n")
    print(f"\t\nEstado inicial: {afn.estado_inicial}\n")
    print(f"\t\nEstado final: {afn.estado_aceptacion}\n")
    print(f"\t\nExpresion Regular: {afn.expresion_regular()}")  # Lista [ ]
    system("pause")
    system("cls")

def unir_2_AFNS_2():
    if verificarLongitud(2,AFNS):  # verificamos que al menos existan 2 AFN´s

        Afn_b = getAFN(AFNS)
        Afn_a = getAFN(AFNS)

        union_Afn = union_afn(Afn_a, Afn_b)
        union_Afn.tipo = "UNION"
        union_Afn.operandos = [Afn_a,Afn_b]

        #union_Afn.generar_diagrama()
        AFNS.append(union_Afn)
        print(union_Afn)

    else:
        system("color 4")
        print("\n\tNecesitas por lo menos crear 2 AFN´s para concatenar\n")

    system("pause")
    system("cls")

def concatenar_2_AFN_3():
    if verificarLongitud(2,AFNS):

        Afn_a = getAFN(AFNS)
        Afn_b = getAFN(AFNS)

        concatenar_Afn = operador_concatenacion(Afn_a, Afn_b)
        concatenar_Afn.tipo = "CONCATENACION"
        concatenar_Afn.operandos = [Afn_a,Afn_b]
        #concatenar_Afn.generar_diagrama()
        AFNS.append(concatenar_Afn)
        print(concatenar_Afn)
    else:
        system("color 4")
        print("\n\tNecesitas por lo menos crear 2 AFn´s para concatenar\n")

    system("pause")
    system("cls")

def cerradura_mas():
    if verificarLongitud(1,AFNS):

        Afn_a = getAFN(AFNS)

        cerradura_Afn = operador_mas(Afn_a)
        cerradura_Afn.tipo = "MAS"
        cerradura_Afn.operandos = [Afn_a]
        AFNS.append(cerradura_Afn)

       # cerradura_Afn.generar_diagrama()
        print(cerradura_Afn)
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")
    system("pause")
    system("cls")

def cerradura_kleen():
    if verificarLongitud(1,AFNS):
        Afn_a = getAFN(AFNS)

        cerradura_Afn = cierre_kleene(Afn_a)
        cerradura_Afn.tipo = "KLEENE"
        cerradura_Afn.operandos = [Afn_a]
        #cerradura_Afn.generar_diagrama()
        AFNS.append(cerradura_Afn)
        print(cerradura_Afn)
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")
    system("pause")
    system("cls")

def operador_pregunta():
    if verificarLongitud(1,AFNS):

        Afn_a = getAFN(AFNS)

        opcional_Afn = operador_integorracion(Afn_a)
        opcional_Afn.tipo = "OPCIONAL"
        opcional_Afn.operandos = [Afn_a]
        #opcional_Afn.generar_diagrama()
        AFNS.append(opcional_Afn)
        print(opcional_Afn)
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")

    system("pause")
    system("cls")

def crear_AFN_desde_ER():
    expresion = input("Ingrese la expresión regular: ")
    afn = construir_AFN(expresion)
    #afn.generar_diagrama("AFN desde ER")
    AFNS.append(afn)
    print("\t\nNuevo AFN creado\n")
    print(f"\t\nAlfabeto : {afn.alfabeto}\n")
    print(f"\t\nEstado inicial: {afn.estado_inicial}\n")
    print(f"\t\nEstado final: {afn.estado_aceptacion}\n")
    print(f"\t\nExprecion Regular: {afn.expresion_regular()}")  # Lis

    print("\nAFN generado con expresión regular:", afn.expresion_regular())
    system("pause")
    system("cls")

def leer_cadena_afn():
    if verificarLongitud(1,AFNS):
        afn = Seleccionar(AFNS)
        cadena = input("Ingrese la cadena: ")
        alfabeto = list(afn.alfabeto)
        print(f"Cadena: {cadena}")
        print(f"Alfabeto: {alfabeto}")

        # Verificar si todos los caracteres de la cadena están en el alfabeto
        if all(caracter in alfabeto for caracter in cadena):
            # Si la cadena está formada solo por caracteres del alfabeto, procesamos la cadena
            if afn.procesar_cadena(cadena):
                system("color 5")
                print("\t\nCadena aceptada\n")
            else:
                system("color 4")
                print("\t\nCadena no aceptada\n")
        else:
            system("color 4")
            print("\t\nAlfabeto invalido: la cadena contiene caracteres no permitidos\n")

    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")

    system("pause")
    system("cls")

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


def verificarLongitud(n,lista):

    if len(lista) >= n:
        return True
    else:
        return False

def mostrarAFN():
    if verificarLongitud(1,AFNS):
        afn = Seleccionar(AFNS)
        print("\t\n...Generando Diagrama...")
        afn.generar_diagrama("AFN")
        print("\n\tDiagrama generado con exito\n\n")
        print(afn)
    else:
        system("color 4")
        print("\n\tNo hay AFNS por mostrar\t\n")

    system("pause")
    system("cls")