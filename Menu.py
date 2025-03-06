
from Build_Afn import *
from os import system
#Frontend
AFNS = []

tituloThomson = """
████████╗██╗  ██╗ ██████╗ ███╗   ███╗███████╗ ██████╗ ███╗   ██╗
╚══██╔══╝██║  ██║██╔═══██╗████╗ ████║██╔════╝██╔═══██╗████╗  ██║
   ██║   ███████║██║   ██║██╔████╔██║███████╗██║   ██║██╔██╗ ██║
   ██║   ██╔══██║██║   ██║██║╚██╔╝██║╚════██║██║   ██║██║╚██╗██║
   ██║   ██║  ██║╚██████╔╝██║ ╚═╝ ██║███████║╚██████╔╝██║ ╚████║
   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═══╝
            
                                            <Josue_Sk8>
        """



def menuThomson():
    texto = """
        [1] Crear AFN Basico
        [2] Unir 2 AFN's
        [3] Concatenar 2 AFN´s
        [4] Cerradura + de un AFN
        [5] Cerradura * de un AFN
        [6] Operador ?
        [7] Salir """

    while True:
        system("color 2")

        print(tituloThomson)
        print(texto)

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
                simbolo = input("Digite el simbolo de transicion: ")
                afn = crear_Afn(simbolo[0])
                AFNS.append(afn)
                afn.generar_diagrama("afn basico")
                print("Nuevo AFN creado")
                system("pause")
                system("cls")
            case 2:
                if verificarLongitud(2): #verificamos que al menos existan 2 AFN´s

                    Afn_b = seleccionarAFN()
                    Afn_a = seleccionarAFN()


                    union_Afn = union_afn(Afn_a, Afn_b)
                    union_Afn.generar_diagrama()
                    AFNS.append(union_Afn)
                    print(union_Afn)

                else:
                    system("color 4")
                    print("\n\tNecesitas por lo menos crear 2 AFn´s para concatenar\n")

                system("pause")
                system("cls")
            case 3:
                if verificarLongitud(2):

                    Afn_a = seleccionarAFN()
                    Afn_b = seleccionarAFN()

                    concatenar_Afn = operador_concatenacion(Afn_a, Afn_b)
                    concatenar_Afn.generar_diagrama()
                    AFNS.append(concatenar_Afn)
                    print(concatenar_Afn)
                else:
                    system("color 4")
                    print("\n\tNecesitas por lo menos crear 2 AFn´s para concatenar\n")

                system("pause")
                system("cls")
            case 4:
                if verificarLongitud(1):

                    Afn_a = seleccionarAFN()

                    cerradura_Afn = operador_mas(Afn_a)
                    cerradura_Afn.generar_diagrama()
                    AFNS.append(cerradura_Afn)
                    print(cerradura_Afn)
                else:
                    system("color 4")
                    print("\n\tPrimero debes de crear un AFN\n")
                system("pause")
                system("cls")
            case 5:
                if verificarLongitud(1):

                    Afn_a = seleccionarAFN()

                    cerradura_Afn = cierre_kleene(Afn_a)
                    cerradura_Afn.generar_diagrama()
                    AFNS.append(cerradura_Afn)
                    print(cerradura_Afn)
                else:
                    system("color 4")
                    print("\n\tPrimero debes de crear un AFN\n")

                system("pause")
                system("cls")
            case 6:
                if verificarLongitud(1):

                    Afn_a = seleccionarAFN()

                    opcional_Afn = operador_integorracion(Afn_a)
                    opcional_Afn.generar_diagrama()
                    AFNS.append(opcional_Afn)
                    print(opcional_Afn)
                else:
                    system("color 4")
                    print("\n\tPrimero debes de crear un AFN\n")

                system("pause")
                system("cls")

            case 7:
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

def seleccionarAFN():

    while True: #bucle para mandar un indice del afn existentes
        system("color 2")
        print("\n\tSeleccione el id del AFN\n\n ")
        rango = range(len(AFNS))
        for i in rango:
            print(f"\t[{i}] .- {AFNS[i].getID()}")

        try:
            indice = int(input("\n>> "))
        except ValueError:
            system("color 4")
            print("\n\tError de entrada digite un valor entero\n")
            system("pause")
            system("cls")
            continue

        if indice in rango:#si el indice introducido esta en el rango del afn
            return AFNS[indice] #entonces devolvemos el afn
        else:
            system("color 4")
            print("\n\tNo existe el AFN\n") # si el indice no existe, volvemos pedir hasta que sea valido
            system("pause")
            system("cls")
def verificarLongitud(n):

    if len(AFNS) >= n:
        return True
    else:
        return False


if __name__ == "__main__":#funcion principal
    menuThomson()
