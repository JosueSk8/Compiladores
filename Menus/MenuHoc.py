from Hocs.Hoc_1 import Hoc1
from Hocs.Hoc_2 import Hoc2
from Hocs.Hoc_3 import Hoc3
from Hocs.Hoc_4 import Hoc4
from Hocs.Hoc_5 import Hoc5
from os import system

ORANGE = "\033[38;5;208m"  # naranja vibrante (índice 208 en 256‑colores)
RESET  = "\033[0m"         # resetear color
verde = "\033[92m"  # Verde

title = f"""
{ORANGE}╔{'═' * 72}╗{RESET}
{ORANGE}║{RESET}{' ' * 72}{ORANGE}║{RESET}
{ORANGE}║{verde}  \t\t██╗  ██╗ ██████╗  ██████╗{' ' * 32}{ORANGE}║{RESET}
{ORANGE}║{verde}  \t\t██║  ██║██╔═══██╗██╔════╝{' ' * 32}{ORANGE}║{RESET}
{ORANGE}║{verde}  \t\t███████║██║   ██║██║     {' ' * 32}{ORANGE}║{RESET}
{ORANGE}║{verde}  \t\t██╔══██║██║   ██║██║     {' ' * 32}{ORANGE}║{RESET}
{ORANGE}║{verde}  \t\t██║  ██║╚██████╔╝╚██████╗{' ' * 32}{ORANGE}║{RESET}
{ORANGE}║{verde}  \t\t╚═╝  ╚═╝ ╚═════╝  ╚═════╝{' ' * 32}{ORANGE}║{RESET}
{ORANGE}║{verde}{' ' * 40}{ORANGE}<{verde}Josue_Sk8{ORANGE}>{ORANGE}                     ║{RESET}
{ORANGE}╚{'═' * 72}╝{RESET}
"""

opciones = """
    \033[92m[\033[97m1\033[92m]\033[97m Hoc 1 Operaciones Aritmeticas
    \033[92m[\033[97m2\033[92m]\033[97m Hoc 2 Asignacion de variables
    \033[92m[\033[97m3\033[92m]\033[97m Hoc 3 Asignacion de Funciones
    \033[92m[\033[97m4\033[92m]\033[97m Hoc 4 Compilacion en una Maquina
    \033[92m[\033[97m5\033[92m]\033[97m Hoc 5 Control de Flujo   
    \033[92m[\033[97m6\033[92m] \033[97mRegresar al menú principal
    
\033[0m
"""



def menuHoc():

    while True:
        print(title)
        print(opciones)
        try:
            opcion = int(input(">> "))
        except ValueError:
            system("color 4")
            print("\n\tError de entrada, digite un valor numerico\n")
            system("pause")
            system("cls")
            continue

        match opcion:
            case 1:
                Hoc1()
            case 2:
                Hoc2()
            case 3:
                Hoc3()
            case 4:
                Hoc4()
            case 5:
                Hoc5()
            case 6:
                system("color 4")
                print("\n\tRegresando al menu principal")
                system("pause")
                system("cls")
                break
            case _:
                system("color 4")
                print("\n\tOpcion invalida")
                system("pause")
                system("cls")



