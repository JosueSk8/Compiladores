
from AFDS_AFNS.Build_Afn import *
from Utilidades.Expresion_regular import *
from Analizadores.AnalizadorLexico import *
from DescensoRecursivo.ER_DescensoRecursivo import ExpresionRegular, ExpresionRegularPostfija
from Utilidades.utilidades import *
from Almacen.almacen import *


titulo = f"""
\033[38;5;196m╔{'═' * 72}╗
\033[38;5;196m║\033[0m                                                                        \033[38;5;196m║\033[0m
\033[38;5;196m║\033[0m    \033[38;5;196m████████╗██╗  ██╗ \033[38;5;208m██████╗ ███╗   ███╗███████╗ \033[38;5;21m██████╗ ███╗   ██╗    \033[38;5;196m║
\033[38;5;196m║\033[0m    \033[38;5;196m╚══██╔══╝██║  ██║\033[38;5;208m██╔═══██╗████╗ ████║██╔════╝\033[38;5;21m██╔═══██╗████╗  ██║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m██║   ███████║\033[38;5;208m██║   ██║██╔████╔██║███████╗\033[38;5;21m██║   ██║██╔██╗ ██║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m██║   ██╔══██║\033[38;5;208m██║   ██║██║╚██╔╝██║╚════██║\033[38;5;21m██║   ██║██║╚██╗██║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m██║   ██║  ██║\033[38;5;208m╚██████╔╝██║ ╚═╝ ██║███████║\033[38;5;21m╚██████╔╝██║ ╚████║    \033[38;5;196m║
\033[38;5;196m║\033[0m       \033[38;5;196m╚═╝   ╚═╝  ╚═╝ \033[38;5;208m╚═════╝ ╚═╝     ╚═╝╚══════╝\033[38;5;21m ╚═════╝ ╚═╝  ╚═══╝    \033[38;5;196m║
\033[38;5;196m║\033[0m                                                                        \033[38;5;196m║\033[0m                                          
\033[38;5;196m║\033[0m                                           \033[38;5;21m<\033[38;5;208mJosue_Sk8\033[38;5;21m>                  \033[38;5;196m║
\033[38;5;196m╚{'═' * 72}╝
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


                except ValueError:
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

    if len(simbolo) > 1:
        print(f"\n\tSolamente se tomara el valor : {simbolo[0]} para el AFN")

    afn = crear_Afn(simbolo[0])
    afn.tipo = "BASICO"
    afn.operandos = [simbolo[0]]
    AFNS.append(afn)

    print("\t\nNuevo AFN creado\n")
    print(f"\t\nAlfabeto : {afn.alfabeto}\n")
    print(f"\t\nEstado inicial: {afn.estado_inicial}\n")
    print(f"\t\nEstado final: {afn.estado_aceptacion}\n")
    print(f"\t\nExpresion Regular: {afn.expresion_regular()}")  # Lista [ ]
    system("pause")
    system("cls")

def unir_2_AFNS_2():
    if verificarLongitud(2, AFNS):
        Afn_b = getAFN(AFNS)
        if Afn_b is None:
            return
        Afn_a = getAFN(AFNS)
        if Afn_a is None:
            AFNS.append(Afn_b)  # Revertimos el pop si se canceló la segunda selección
            return

        union_Afn = union_afn(Afn_a, Afn_b)
        union_Afn.tipo = "UNION"
        union_Afn.operandos = [Afn_a, Afn_b]

        AFNS.append(union_Afn)
        print(union_Afn)
    else:
        system("color 4")
        print("\n\tNecesitas por lo menos crear 2 AFN´s para unir\n")

    system("pause")
    system("cls")



def concatenar_2_AFN_3():
    if verificarLongitud(2, AFNS):
        Afn_a = getAFN(AFNS)
        if Afn_a is None:
            return
        Afn_b = getAFN(AFNS)
        if Afn_b is None:
            AFNS.append(Afn_a)  # Revertimos el pop si se canceló la segunda selección
            return

        concatenar_Afn = operador_concatenacion(Afn_a, Afn_b)
        concatenar_Afn.tipo = "CONCATENACION"
        concatenar_Afn.operandos = [Afn_a, Afn_b]

        AFNS.append(concatenar_Afn)
        print(concatenar_Afn)
    else:
        system("color 4")
        print("\n\tNecesitas por lo menos crear 2 AFN´s para concatenar\n")

    system("pause")
    system("cls")


def cerradura_mas():
    if verificarLongitud(1, AFNS):
        Afn_a = getAFN(AFNS)
        if Afn_a is None:
            return

        cerradura_Afn = operador_mas(Afn_a)
        cerradura_Afn.tipo = "MAS"
        cerradura_Afn.operandos = [Afn_a]

        AFNS.append(cerradura_Afn)
        print(cerradura_Afn)
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")

    system("pause")
    system("cls")

def cerradura_kleen():
    if verificarLongitud(1, AFNS):
        Afn_a = getAFN(AFNS)
        if Afn_a is None:
            return

        cerradura_Afn = cierre_kleene(Afn_a)
        cerradura_Afn.tipo = "KLEENE"
        cerradura_Afn.operandos = [Afn_a]

        AFNS.append(cerradura_Afn)
        print(cerradura_Afn)
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")

    system("pause")
    system("cls")


def operador_pregunta():
    if verificarLongitud(1, AFNS):
        Afn_a = getAFN(AFNS)
        if Afn_a is None:
            return

        opcional_Afn = operador_integorracion(Afn_a)
        opcional_Afn.tipo = "OPCIONAL"
        opcional_Afn.operandos = [Afn_a]

        AFNS.append(opcional_Afn)
        print(opcional_Afn)
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")

    system("pause")
    system("cls")


def crear_AFN_desde_ER():
    expresion = input("Ingrese la expresión regular: ")

    # Genera la cadena simbólica (como L.L+.L?) y los tokens
    cadenaSimbolica = generar_cadena_simbólica(expresion, ER)
    tokens = lexemas(ER, expresion, cadenaSimbolica)

    #  Nuevo parser postfijo con descenso recursivo
    parser_postfijo = ExpresionRegularPostfija(tokens)
    postfija = parser_postfijo.analizar()

    print(f"Expresión infija: {expresion}")
    print(f"Expresión postfija: {postfija}")

    # Validar también con el parser original si deseas doble chequeo
    parser = ExpresionRegular(tokens)

    if postfija and parser.analizar():
        print("Cadena aceptada")

        afn = construir_AFN(postfija)

        AFNS.append(afn)
        print("\n\tNuevo AFN creado\n")
        print(f"\tAlfabeto : {afn.alfabeto}\n")
        print(f"\tEstado inicial: {afn.estado_inicial}\n")
        print(f"\tEstado final: {afn.estado_aceptacion}\n")
        print(f"\tExpresión Regular: {afn.expresion_regular()}\n")

        print("\nAFN generado con expresión regular:", afn.expresion_regular())

    else:
        print("Error de cadena")

    system("pause")
    system("cls")


def leer_cadena_afn():
    if verificarLongitud(1, AFNS):
        afn = Seleccionar(AFNS)
        if afn is None:
            return

        cadena = input("Ingrese la cadena: ")
        alfabeto = list(afn.alfabeto)

        print(f"Cadena: {cadena}")
        print(f"Alfabeto: {alfabeto}")

        if all(caracter in alfabeto for caracter in cadena):
            if afn.procesar_cadena(cadena):
                system("color 5")
                print("\t\nCadena aceptada\n")
            else:
                system("color 4")
                print("\t\nCadena no aceptada\n")
        else:
            system("color 4")
            print("\t\nAlfabeto inválido: la cadena contiene caracteres no permitidos\n")
    else:
        system("color 4")
        print("\n\tPrimero debes de crear un AFN\n")

    system("pause")
    system("cls")

def mostrarAFN():
    if verificarLongitud(1, AFNS):
        afn = Seleccionar(AFNS)
        if afn is None:
            return

        print("\t\n...Generando Diagrama...")
        afn.generar_diagrama("AFN")
        print("\n\tDiagrama generado con éxito\n\n")
        print(afn)
    else:
        system("color 4")
        print("\n\tNo hay AFNs por mostrar\t\n")

    system("pause")
    system("cls")
