from os import system
from Menu_Thomson import menuThomson
from Menu_AFD import  menuAFD


titulo = """
███╗   ███╗███████╗███╗   ██╗██╗   ██╗
████╗ ████║██╔════╝████╗  ██║██║   ██║
██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║
██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║
██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝
╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝ 
                                     
                            <Josue_Sk8>
          
                             """

menu_opciones = """
    [1] Construir AFN con construcion Thomsom
    [2] Construir AFD
    [3] Salir
"""

def menuPrincipal():

    while True:
        system("color 5")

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