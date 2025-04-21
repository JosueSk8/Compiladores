
from os import system
from Menu_Thomson import Seleccionar
from Menu_Thomson import construir_AFN
from AFD import AFD
from Menu_Thomson import verificarLongitud
from Menu_Thomson import AFNS
from GuardarAFD import*

AFDS = cargar_afds()


titulo = """


\033[38;5;226m    ███╗   ███╗\033[38;5;196m███████╗ \033[38;5;208m███╗   ██╗██╗   ██╗     █████╗ ███████ ██████╗ 
\033[38;5;226m    ████╗ ████║\033[38;5;196m██╔════╝ \033[38;5;208m████╗  ██║██║   ██║    ██╔══██╗██╔════╝██╔══██╗
\033[38;5;226m    ██╔████╔██║\033[38;5;196m█████╗   \033[38;5;208m██╔██╗ ██║██║   ██║    ███████║█████╗  ██║  ██║
\033[38;5;226m    ██║╚██╔╝██║\033[38;5;196m██╔══╝   \033[38;5;208m██║╚██╗██║██║   ██║    ██╔══██║██╔══╝  ██║  ██║
\033[38;5;226m    ██║ ╚═╝ ██║\033[38;5;196m███████╗ \033[38;5;208m██║ ╚████║╚██████╔╝    ██║  ██║██║     ██████╔╝
\033[38;5;226m    ╚═╝     ╚═╝\033[38;5;196m╚══════╝ \033[38;5;208m╚═╝  ╚═══╝ ╚═════╝     ╚═╝  ╚═╝╚═╝     ╚═════╝ 
                              \033[38;5;208m<\033[38;5;226mJosue_Sk8\033[38;5;208m>
"""



menu_opciones = """
    \033[38;5;226m[\033[97m1\033[38;5;226m]\033[97m Crear AFD mediante Expresión Regular
    \033[38;5;226m[\033[97m2\033[38;5;226m]\033[97m Convertir AFN a AFD
    \033[38;5;226m[\033[97m3\033[38;5;226m]\033[97m Mostrar AFD
    \033[38;5;226m[\033[97m4\033[38;5;226m]\033[97m Leer cadena mediante AFD
    \033[38;5;226m[\033[97m5\033[38;5;226m] \033[97mRegresar al menú principal
\033[0m
"""


def menuAFD():

    while True:
        system("color 1")
        print(titulo)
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
                try:
                    CrearAFD_ER()
                except IndexError:
                    system("color 4")
                    print("\t\nExpresion invalida\t\n")
                
                system("pause")
                system("cls")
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
    # Se crea primero el AFN y luego se pasa a AFD reciclando las funciones
    expresion = input("Digite la expresión: ")
    afn = construir_AFN(expresion)
    nuevoAFD = AFD(afn)
    
    nuevoAFD.imprimir_tabla_transiciones()
    AFDS.append(nuevoAFD)  # Agregar a la lista actual
    guardar_afns_json([nuevoAFD])  # Guardar solo el nuevo AFD sin sobrescribir
    print(nuevoAFD)


def convertirAFN_AFD():
    if verificarLongitud(1, AFNS):
        afn = Seleccionar(AFNS)
        nuevoAFD = AFD(afn)
        
        nuevoAFD.imprimir_tabla_transiciones()
        AFDS.append(nuevoAFD)  # Agregar a la lista actual
        guardar_afns_json([nuevoAFD])  # Guardar solo el nuevo AFD sin sobrescribir
    else:
        system("color 4")
        print("\t\nNo existe ningún AFN. Primero debes crear uno\n")

    system("pause")
    system("cls")

def mostrarAFD():
    if verificarLongitud(1, AFDS):
        afd = Seleccionar(AFDS)
        print("...Generando Diagrama...")
        afd.generar_diagrama("mi_afd")
        print(afd)
    else:
        system("color 4")
        print("\t\nNo existe ningun AFD\n\t")
    system("pause")
    system("cls")


def LeerCadenaAFD():
    if verificarLongitud(1, AFDS):
        afd = Seleccionar(AFDS)
        cadena = input("Ingrese la cadena: ")
        alfabeto = list(afd.alfabeto)  # Convertimos el conjunto en lista solo para imprimirlo
        print(f"Cadena: {cadena}")
        print(f"Alfabeto: {alfabeto}")

        # Verificar si todos los caracteres de la cadena están en el alfabeto
        if all(caracter in afd.alfabeto for caracter in cadena):
            # Si la cadena está formada solo por caracteres del alfabeto, procesamos la cadena
            if afd.procesar_cadena(cadena):
                system("color 5")
                print("\t\nCadena aceptada\n")
                print(afd)
            else:
                system("color 4")
                print("\t\nCadena no aceptada\n")
        else:
            system("color 4")
            print("\t\nError: La cadena contiene caracteres fuera del alfabeto\n")

    else:
        system("color 4")
        print("\n\tPrimero debes crear un AFD\n")

    system("pause")
    system("cls")
