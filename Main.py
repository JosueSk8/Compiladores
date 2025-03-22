from os import system
from Menu_Thomson import menuThomson
from Menu_AFD import  menuAFD
from Unir_Automatas import unirAutomatas
from Menu_Thomson import AFNS


titulo = """
\033[38;5;208m██████╗  \033[38;5;196m██████╗ \033[38;5;226m███╗   ███╗██████╗ ██╗██╗     ███████╗██████╗ ███████╗
\033[38;5;208m██╔════╝\033[38;5;196m██╔═══██╗\033[38;5;226m████╗ ████║██╔══██╗██║██║     ██╔════╝██╔══██╗██╔════╝
\033[38;5;208m██║     \033[38;5;196m██║   ██║\033[38;5;226m██╔████╔██║██████╔╝██║██║     █████╗  ██████╔╝███████╗
\033[38;5;208m██║     \033[38;5;196m██║   ██║\033[38;5;226m██║╚██╔╝██║██╔═══╝ ██║██║     ██╔══╝  ██╔══██╗╚════██║
\033[38;5;208m╚██████╗\033[38;5;196m╚██████╔╝\033[38;5;226m██║ ╚═╝ ██║██║     ██║███████╗███████╗██║  ██║███████║
\033[38;5;208m ╚═════╝\033[38;5;196m ╚═════╝ \033[38;5;226m╚═╝     ╚═╝╚═╝     ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚══════╝
                                               \033[38;5;208m <Josue_Sk8>
"""
                                                                                                                       


menu_opciones = """
\033[97m    [1] Construir AFN con construcción Thomsom
\033[97m    [2] Construir AFD
\033[97m    [3] Unir Autómatas
\033[97m    [4] Salir
\033[0m
"""

def menuPrincipal():

    while True:
        system("color 5")

        #print(titulo)
        print(titulo)
        print(f"\t\n{menu_opciones}")

        try:
            opcion = int(input(">> "))
        except ValueError:
            system("color 4")
            print("\n\tError de entrada digite un valor entero\n")
            system("pause")
            system("cls")
            continue
        match opcion:
            case 1:
                system("cls")
                menuThomson()
            case 2:
               system("cls")
               menuAFD()
            case 3: 
                afn_unificado = unirAutomatas()
                if afn_unificado == None:
                    pass
                else:
                    #print(afn_unificado)
                    AFNS.append(afn_unificado)
                    print("\t\n...Generando Diagrama...\n\t")
                    afn_unificado.generar_diagrama("AFN")
                    print("\t\nDiagrama generado con exito\n")
                    system("pause")
                    system("cls")

            case 4:
                system("color 7")
                print("\n\tFin del programa\n")
                system("pause")
                system("cls")
                break
            case _:
                system("color 4")
                print("\n\tOpcion invalida, vuelva a introducir una opcion\n\n")
                system("pause")
                system("cls")


if __name__ == "__main__":
    menuPrincipal()