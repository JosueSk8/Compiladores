from os import system
from E_Aritmeticas import DescensoAritmeticas,DescensoAritmeticasPostfija,convertir_postfija_simbolica_a_real,evaluar_postfija
from almacen import AFD_GRAMATICA,AFDS,ER,GRAMATICAS
from Gramatica_De_Gramaticas import Gramatica
from utilidades import verificarLongitud, Seleccionar, SimbolosTerminales_noTerminales
from AnalizadorLexico import generar_cadena_simbólica,lexemas
from AnalizadorLL1 import construir_gramatica_desde_cadena, construir_tabla_LL1, \
    convertir_tabla_ll1_a_tokens, convertir_terminales_a_tokens_en_tabla, analizar_ll1,asignarToken_Terminal
from First_Follow import *
from GuardarGramatica import *
from utilidades import seleccionar_gramatica,imprimir_gramatica

titulo = """

\033[38;5;196m█████╗        \033[38;5;220m███████╗\033[38;5;226m██╗\033[38;5;208m███╗   ██╗\033[38;5;226m████████╗ \033[38;5;196m█████╗ ████████╗\033[38;5;226m██╗ \033[38;5;196m██████╗ \033[38;5;208m██████╗ 
\033[38;5;196m██╔══██╗       \033[38;5;220m██╔════╝\033[38;5;226m██║\033[38;5;208m████╗  ██║\033[38;5;226m╚══██╔══╝\033[38;5;196m██╔══██╗╚══██╔══╝\033[38;5;226m██║\033[38;5;196m██╔════╝\033[38;5;208m██╔═══██╗
\033[38;5;196m███████║       \033[38;5;220m███████╗\033[38;5;226m██║\033[38;5;208m██╔██╗ ██║\033[38;5;226m   ██║   \033[38;5;196m███████║   ██║   \033[38;5;226m██║\033[38;5;196m██║     \033[38;5;208m██║   ██║
\033[38;5;196m██╔══██║       \033[38;5;220m╚════██║\033[38;5;226m██║\033[38;5;208m██║╚██╗██║\033[38;5;226m   ██║   \033[38;5;196m██╔══██║   ██║   \033[38;5;226m██║\033[38;5;196m██║     \033[38;5;208m██║   ██║  
\033[38;5;196m██║  ██║██╗    \033[38;5;220m███████║\033[38;5;226m██║\033[38;5;208m██║ ╚████║\033[38;5;226m   ██║   \033[38;5;196m██║  ██║   ██║   \033[38;5;226m██║\033[38;5;196m╚██████╗\033[38;5;208m╚██████╔╝
\033[38;5;196m╚═╝  ╚═╝╚═╝    \033[38;5;220m╚══════╝\033[38;5;226m╚═╝\033[38;5;208m╚═╝  ╚═══╝\033[38;5;226m   ╚═╝   \033[38;5;196m╚═╝  ╚═╝   ╚═╝   \033[38;5;208m╚═════╝\033[38;5;196m╚═════╝ 

\033[38;5;208m                                                <\033[38;5;226mJosue_Sk8\033[38;5;208m>

    \033[38;5;196m{--------------------------------------------------------------------}
           \033[38;5;208m{------------\033[97mAnalizador Sintatico\033[38;5;208m-----------------}
    \033[38;5;196m {--------------------------------------------------------------------}
"""

opciones = """
            
    \033[38;5;226m[\033[97m1\033[38;5;226m] \033[97mDescenso Recursivo calculadora
    \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mDescenso Recursivo gramaticas de gramaticas
    \033[38;5;226m[\033[97m3\033[38;5;226m] \033[97mAnalisis LL1
    \033[38;5;226m[\033[97m4\033[38;5;226m] \033[97mRegresar al menú principal
            """


def menuSintatico():

    while True:
        print(titulo)
        print(opciones)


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
                    calculadora()
                except AttributeError:
                    print("Error de cadena")

                system("pause")
                system("cls")
            case 2:
                gramaticasDegramaticas()
                system("pause")
                system("cls")

            case 3:
                AnalisisLL1()

                system("pause")
                system("cls")
            case 4:
                system("cls")
                break
            case _:
                system("color 4")
                print("Opcion invalida")
                system("pause")
                system("cls")


def calculadora():

    if verificarLongitud(1,AFDS):

        afd = Seleccionar(AFDS)
        cadena = input(". Digite una cadena: ")
        cadenaSimbolica = generar_cadena_simbólica(cadena,afd)
        tokens = lexemas(afd, cadena, cadenaSimbolica)

        parser = DescensoAritmeticas(tokens)



        if parser.analizar():
            parser2 = DescensoAritmeticasPostfija(tokens)
            postfija_simbolica = parser2.analizar()  # Por ejemplo: "D D + D /"

            postfija_real = convertir_postfija_simbolica_a_real(postfija_simbolica, tokens)
            print("Postfija real:", postfija_real)

            resultado = evaluar_postfija(postfija_real)
            print("Resultado:", resultado)
            print("Cadena válida ✅")
        else:
            print("Cadena inválida ❌")



    else:
        print("NO hay AFNS")

def gramaticasDegramaticas():

    gramatica = input("Escribe tu gramática: ")  # Ej: S->L L D;L->D L|L;

    # 1. Convertir a cadena simbólica (si es necesario)
    cadenaSimbolica = generar_cadena_simbólica(gramatica, AFD_GRAMATICA)

    # 2. Obtener tokens
    tokens = lexemas(AFD_GRAMATICA, gramatica, cadenaSimbolica)  # lista de Lexema

    # 3. Crear parser y analizar
    parser = Gramatica(tokens)

    try:
        parser.analizar()
        print("Gramática válida ✅")

        #  Guardar en JSON si es válida
        guardar_gramatica(gramatica)

    except SyntaxError as e:
        print(f"Gramática inválida ❌: {e}")


def prueba3():
    #esto ya
    cadena = """E -> T Ep; Ep -> OR T Ep|ε; T -> C Tp; Tp -> conc C Tp | ε; C-> F Cp; Cp -> CerrPos Cp | CerrKleen Cp | Opc Cp | ε; F-> ParIzq E ParDer | simb;"""

    cadenaSimbolica = generar_cadena_simbólica(cadena, AFD_GRAMATICA)

    print("Analizando la gramatica")
    tokens = lexemas(AFD_GRAMATICA, cadena, cadenaSimbolica)
    tokens_numericos = [t.token for t in tokens]

    parser = Gramatica(tokens)

    parser.analizar()


    #esto tambien ya
    gramatica = construir_gramatica_desde_cadena(cadena)
    print(gramatica) #imprime la gramatica en diccionario
    for l, v in gramatica.items():
        print(f"{l} -> {v}")


    #ya
    no_terminales = set(gramatica.keys())
    terminales = set()

    for reglas in gramatica.values():
        for produccion in reglas:
            for simbolo in produccion:
                if simbolo not in no_terminales and simbolo != 'epsilon':
                    terminales.add(simbolo)

    # Impresión de tablas
    print("=" * 45)
    print("|  Símbolo   |     Tipo         |")
    print("-" * 45)
    for nt in sorted(no_terminales):
        print(f"| {nt:<11} | {'No Terminal':<15} |")
    print("=" * 45)
    for t in sorted(terminales):
        print(f"| {t:<11} | {'Terminal':<15} |")
    print("=" * 45)
    #

    #ya
    simbolo_inicial = list(gramatica.keys())[0]

    first = calcular_first(gramatica)
    follow = calcular_follow(gramatica, first, simbolo_inicial)
    tabla_ll1 = construir_tabla_LL1(gramatica, first, follow)

    imprimir_conjuntos(first, "first")
    imprimir_conjuntos(follow, "follow")
    imprimir_tabla_LL1(tabla_ll1)
    #
    #mapa = asignarToken_Terminal(terminales)  # Se comento para ahorrar tiempo
    #mapa["$"] = 0
    mapa = { #Solo para pruebas, se debe de borrar este mapa ya que la funcion de arriba asigna los tokens el usuario de forma manual
        "OR":10,
        "conc":20,
        "CerrPos":30,
        "CerrKleen":40,
        "Opc":50,
        "ParIzq":60,
        "ParDer":70,
        "simb":80,
        "$":0
    }
    print("Tokens")
    for clave, valor in mapa.items():
        print(f"Terminal: {clave} -> Token: {valor}")
    #



    sigma = input("Ingrese una cadena sigma: ")  # este sera un input
    cadenaSimbolica = generar_cadena_simbólica(sigma, ER)

    tokens_sigma = lexemas(ER, sigma, cadenaSimbolica)
    tokens_numericos_sigma = []  # Arreglo de tokens numericos de la cadena sigma

    print("Tokens de sigma")
    for token in tokens_sigma:
        tokens_numericos_sigma.append(token.token)

    print(tokens_numericos_sigma)

    tabla_ll1_tokens = convertir_tabla_ll1_a_tokens(tabla_ll1, mapa)

    print("tabla tokens")
    for token, valor in tabla_ll1_tokens.items():
        print(f"{token} -> {valor}")

    print(tokens_numericos_sigma)  # [60,80,10,80,70,30]
    tokens_numericos_sigma.append(mapa["$"])  # se agrego el nuevo token
    print(tokens_numericos_sigma)  # [60,80,10,80,70,30]

    print("Tokens de la tabla LL1")

    for token, value in tabla_ll1_tokens.items():
        print(f"{token} -> {value}")

    nuevosTokens = convertir_terminales_a_tokens_en_tabla(tabla_ll1, mapa)
    print("Nuevos tokens")
    for token, value in nuevosTokens.items():
        print(f"token {token} -> {value}")

    print("\nTokens numéricos de la cadena a analizar:", tokens_numericos_sigma)
    print("\nSimbolo inicial:", simbolo_inicial)
    print("\nClaves de la tabla LL(1):", nuevosTokens.keys())

    # Usar la tabla convertida con tokens numéricos
    resultado = analizar_ll1(tokens_numericos_sigma, nuevosTokens, simbolo_inicial, mapa, sigma)
    print("\nResultado del análisis:", "Cadena aceptada" if resultado else "Error de análisis")


def AnalisisLL1():
    if not verificarLongitud(1, GRAMATICAS):
        system("color 4")
        print("No hay gramáticas. Por favor, crea una.")

        return

    seleccion = seleccionar_gramatica(GRAMATICAS)
    cadena_gramatica = seleccion["gramatica"]

    system("color 1")
    gramatica = construir_gramatica_desde_cadena(cadena_gramatica)
    imprimir_gramatica(gramatica)
    system("pause")
    no_terminales = set(gramatica.keys())
    terminales = set()
    system("color b")
    SimbolosTerminales_noTerminales(gramatica, terminales, no_terminales)
    system("pause")


    simbolo_inicial = list(gramatica.keys())[0]
    first = calcular_first(gramatica)
    follow = calcular_follow(gramatica, first, simbolo_inicial)
    tabla_ll1 = construir_tabla_LL1(gramatica, first, follow)
    system("color d")
    imprimir_conjuntos(first, "First")
    imprimir_conjuntos(follow, "Follow")
    system("pause")

    system("color E")
    imprimir_tabla_LL1(tabla_ll1)

    system("pause")
    # Mapa de tokens simbólicos a enteros
    mapa = asignarToken_Terminal(terminales)
    mapa["$"] = 0


    print("\nTokens asignados a los símbolos terminales:")
    for clave, valor in mapa.items():
        print(f"  {clave:<10} -> {valor}")

    AFD = Seleccionar(AFDS)  # Selección del AFD para la cadena sigma

    while True:
        sigma = input("\nIngrese una cadena sigma: ")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)

        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_numericos_sigma = [token.token for token in tokens_sigma]
        tokens_numericos_sigma.append(mapa["$"])  # Añadir fin de cadena

        #tabla_ll1_tokens = convertir_tabla_ll1_a_tokens(tabla_ll1, mapa)
        tabla_tokens_final = convertir_terminales_a_tokens_en_tabla(tabla_ll1, mapa)

        print("\nTokens numéricos de la cadena a analizar:")
        print(tokens_numericos_sigma)

        resultado = analizar_ll1(tokens_numericos_sigma, tabla_tokens_final, simbolo_inicial, mapa, sigma)
        print("\nResultado del análisis:", "✅ Cadena aceptada" if resultado else "❌ Error de análisis")

        if input("¿Deseas analizar otra cadena sigma? (si / no): ").strip().lower() == "no":
            break


