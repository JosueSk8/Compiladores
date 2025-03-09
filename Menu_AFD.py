
from os import system


titulo_menu = """
███╗   ███╗███████╗███╗   ██╗██╗   ██╗     █████╗ ███████╗██████╗ 
████╗ ████║██╔════╝████╗  ██║██║   ██║    ██╔══██╗██╔════╝██╔══██╗
██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║    ███████║█████╗  ██║  ██║
██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║    ██╔══██║██╔══╝  ██║  ██║
██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝    ██║  ██║██║     ██████╔╝
╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝     ╚═╝  ╚═╝╚═╝     ╚═════╝ 
                                                                
    
"""

menu_opciones = """
    [1] Crear AFD mediante Expresion Regular
    [2] Convertir AFN a AFD
    [3] Regresar al menu principal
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
                pass
            case 2:
                pass
            case 3:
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
