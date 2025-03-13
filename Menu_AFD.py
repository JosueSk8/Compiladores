
from os import system
from Menu_Thomson import Seleccionar, crear_AFN_desde_ER
from AFD import AFD
from Menu_Thomson import verificarLongitud
from Menu_Thomson import AFNS

AFDS = [] #Lista de AFDS

titulo_menu = """
███╗   ███╗███████╗███╗   ██╗██╗   ██╗     █████╗ ███████╗██████╗ 
████╗ ████║██╔════╝████╗  ██║██║   ██║    ██╔══██╗██╔════╝██╔══██╗
██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║    ███████║█████╗  ██║  ██║
██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║    ██╔══██║██╔══╝  ██║  ██║
██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝    ██║  ██║██║     ██████╔╝
╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝     ╚═╝  ╚═╝╚═╝     ╚═════╝ 
                                                                
                                            <Josue_Sk8>
"""

menu_opciones = """
    [1] Crear AFD mediante Expresion Regular
    [2] Convertir AFN a AFD
    [3] Mostrar AFD
    [4] Leer cadena Mediante AFD
    [5] Regresar al menu principal
"""


def menuAFD():

    while True:
        system("color 1")
        print(titulo_menu)
        print(menu_opciones)
        try:
            opcion = int(input(">> "))
        except:
            system("color 4")
            print("\n\tError de entrada digite un valor entero\n")
            system("pause")
            system("cls")
            continue
        match opcion:
            case 1:
                CrearAFD_ER()
            case 2:
                convertirAFN_AFD()
            case 3:
                mostrarAFD()
            case 4:
                LeerCadenaAFD()

            case 5:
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

def CrearAFD_ER():
    print("\n\tEn Programacion\n\t")
    system("pause")
    system("cls")


def convertirAFN_AFD():
    if verificarLongitud(1, AFNS):
        afn = Seleccionar(AFNS)
        nuevoAFD = AFD(afn)
        nuevoAFD.imprimir_tabla_transiciones()  # Imprimir la tabla de transiciones
        nuevoAFD.generar_diagrama("mi_afd")
        AFDS.append(nuevoAFD)
    else:
        system("color 4")
        print("\t\nNo existe ningun AFN. Primero debes crear uno\n")

    system("pause")
    system("cls")

def mostrarAFD():
    if verificarLongitud(1, AFDS):
        afd = Seleccionar(AFDS)
        afd.generar_diagrama("mi_afd")
    else:
        system("color 4")
        print("\t\nNo existe ningun AFD\n\t")
    system("pause")
    system("cls")

def LeerCadenaAFD():
    print("\n\tEn Programacion\n\t")
    system("pause")
    system("cls")
