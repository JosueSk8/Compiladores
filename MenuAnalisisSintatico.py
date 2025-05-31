from os import system
from E_Aritmeticas import DescensoAritmeticas

from Menu_Thomson import verificarLongitud,Seleccionar
from Menu_AFD import AFDS
from AnalizadorLexico import AnalizadorLexico,generar_cadena_simbólica,lexemas

titulo = """

\033[38;5;196m█████╗        \033[38;5;220m███████╗\033[38;5;226m██╗\033[38;5;208m███╗   ██╗\033[38;5;226m████████╗ \033[38;5;196m█████╗ \033[38;5;208m████████╗\033[38;5;226m██╗ \033[38;5;196m██████╗ \033[38;5;220m██████╗ 
\033[38;5;196m██╔══██╗       \033[38;5;220m██╔════╝\033[38;5;226m██║\033[38;5;208m████╗  ██║\033[38;5;226m╚══██╔══╝\033[38;5;196m██╔══██╗\033[38;5;208m╚══██╔══╝\033[38;5;226m██║\033[38;5;196m██╔════╝\033[38;5;208m██╔═══██╗
\033[38;5;196m███████║       \033[38;5;220m███████╗\033[38;5;226m██║\033[38;5;208m██╔██╗ ██║\033[38;5;226m   ██║   \033[38;5;196m███████║   ██║   \033[38;5;226m██║\033[38;5;196m██║     \033[38;5;208m██║   ██║
\033[38;5;196m██╔══██║       \033[38;5;220m╚════██║\033[38;5;226m██║\033[38;5;208m██║╚██╗██║\033[38;5;226m   ██║   \033[38;5;196m██╔══██║   ██║   \033[38;5;226m██║\033[38;5;196m██║     \033[38;5;208m██║   ██║  
\033[38;5;196m██║  ██║██╗    \033[38;5;220m███████║\033[38;5;226m██║\033[38;5;208m██║ ╚████║\033[38;5;226m   ██║   \033[38;5;196m██║  ██║   ██║   \033[38;5;226m██║\033[38;5;208m╚██████╗\033[38;5;196m╚██████╔╝
\033[38;5;196m╚═╝  ╚═╝╚═╝    \033[38;5;220m╚══════╝\033[38;5;226m╚═╝\033[38;5;208m╚═╝  ╚═══╝\033[38;5;226m   ╚═╝   \033[38;5;196m╚═╝  ╚═╝   ╚═╝   \033[38;5;208m╚═════╝ \033[38;5;196m╚═════╝ 

\033[38;5;208m                                                <\033[38;5;226mJosue_Sk8\033[38;5;208m>
"""

opciones = """
            
            \033[38;5;226m[\033[97m1\033[38;5;226m] \033[97mDesenso Recursivo calculadora
            \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mDesenso Recursivo gramaticas de gramaticas
            \033[38;5;226m[\033[97m3\033[38;5;226m] \033[97mAnalisis LL1
            \033[38;5;226m[\033[97m4\033[38;5;226m] \033[97mRegresar al menú principal
            """


def menuSintatico():

    while True:
        print(titulo)
        print(opciones)
        opcion = int(input(">> "))

        match opcion:
            case 1:
                calculadora()
                system("pause")
                system("cls")
            case 2:
                pass
            case 3:
                pass
            case 4:
                system("cls")
                break
            case _:
                pass


def calculadora():

    if verificarLongitud(1,AFDS):

        afd = Seleccionar(AFDS)
        cadena = input(". Digite una cadena: ")
        cadenaSimbolica = generar_cadena_simbólica(cadena,afd)
        tokens = lexemas(afd, cadena, cadenaSimbolica)

        parser = DescensoAritmeticas(tokens)

        if parser.analizar():
            print("Cadena válida ✅")
        else:
            print("Cadena inválida ❌")



    else:
        print("NO hay AFNS")
calculadora()