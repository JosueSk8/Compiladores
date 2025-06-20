from os import (system)
from Menu_Thomson import menuThomson
from Menu_AFD import  menuAFD
from Unir_Automatas import unirAutomatas
from Menu_Thomson import AFNS   
from AnalizadorLexico import AnalizarLexicamente
from MenuAnalisisSintatico import menuSintatico
from Borrar_Editar import menuOpciones
from MenuHoc import  menuHoc


titulo = """
\033[38;5;208m██████╗  \033[38;5;196m██████╗ \033[38;5;226m███╗   ███╗██████╗ ██╗██╗     ███████╗██████╗ ███████╗
\033[38;5;208m██╔════╝\033[38;5;196m██╔═══██╗\033[38;5;226m████╗ ████║██╔══██╗██║██║     ██╔════╝██╔══██╗██╔════╝
\033[38;5;208m██║     \033[38;5;196m██║   ██║\033[38;5;226m██╔████╔██║██████╔╝██║██║     █████╗  ██████╔╝███████╗
\033[38;5;208m██║     \033[38;5;196m██║   ██║\033[38;5;226m██║╚██╔╝██║██╔═══╝ ██║██║     ██╔══╝  ██╔══██╗╚════██║
\033[38;5;208m╚██████╗\033[38;5;196m╚██████╔╝\033[38;5;226m██║ ╚═╝ ██║██║     ██║███████╗███████╗██║  ██║███████║
\033[38;5;208m ╚═════╝\033[38;5;196m ╚═════╝ \033[38;5;226m╚═╝     ╚═╝╚═╝     ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚══════╝
                                                \033[38;5;196m<\033[38;5;208mJosue_Sk8\033[38;5;196m>

    \033[38;5;196m{--------------------------------------------------------------------}
        \033[38;5;208m{-------------\033[97mAnalizador Lexico y Sintatico\033[38;5;208m-----------------}
    \033[38;5;196m{--------------------------------------------------------------------}
"""
                                                                                                                       


menu_opciones = """
    \033[38;5;226m[\033[97m1\033[38;5;226m] \033[97mConstruir AFN mediante Thomsom
    \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mConstruir AFD
    \033[38;5;226m[\033[97m3\033[38;5;226m] \033[97mUnion de Autómatas para Analizador Lexico
    \033[38;5;226m[\033[97m4\033[38;5;226m] \033[97mAnalizador Lexico
    \033[38;5;226m[\033[97m5\033[38;5;226m] \033[97mAnalizador Sintatico
    \033[38;5;226m[\033[97m6\033[38;5;226m] \033[97mHoc´s
    \033[38;5;226m[\033[97m7\033[38;5;226m] \033[97mOpciones
    \033[38;5;226m[\033[97m8\033[38;5;226m] \033[97mSalir
\033[0m
"""

def menuPrincipal():

    while True:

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
                try:
                    AnalizarLexicamente()
                    
                except TypeError:
                    system("color 4")
                    print("\n\tError este AFD no se puede analizar ya que no tiene tokens\n\t")
                    system("pause")
                    system("cls")

            case 5:
                system("cls")
                menuSintatico()
            case 6:
                system("cls")
                menuHoc()

            case 7:
                system("cls")
                menuOpciones()

            case 8:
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