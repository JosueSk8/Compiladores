from os import system
from E_Aritmeticas import DescensoAritmeticas,DescensoAritmeticasPostfija,convertir_postfija_simbolica_a_real,evaluar_postfija
from almacen import AFD_GRAMATICA,cargar_afds, GRAMATICAS
from Gramatica_De_Gramaticas import Gramatica
from utilidades import verificarLongitud, Seleccionar, SimbolosTerminales_noTerminales
from AnalizadorLexico import generar_cadena_simbólica,lexemas
from AnalizadorLL1 import * 
from First_Follow import First,Follow
from GuardarGramatica import *
from utilidades import seleccionar_gramatica,imprimir_gramatica
from AnalizadorSLR import *
from AFD_LR0 import *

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
    \033[38;5;226m[\033[97m4\033[38;5;226m] \033[97mAnalisis LR0
    \033[38;5;226m[\033[97m5\033[38;5;226m] \033[97mRegresar al menú principal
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

                    system("color 4")
                    print("\n\tError de cadena")
                    system("pause")
                    system("cls")

                except ZeroDivisionError:
                    system("color 4")
                    print("\n\n\tNo se permite las diviciones entre cero\n\n")
                    system("pause")
                    system("cls")
                
            case 2:
                gramaticasDegramaticas()
                system("pause")
                system("cls")

            case 3:

                try:

                    AnalisisLL1()
                except IndexError:
                    system("color 4")
                    print("\n\t\tError al leer la gramatica\n")

            case 4: 
                try: 
                    AnalisisSLR()
                except IndexError: 
                    system("color 5")
                    print("\n\t\tError al leer la gramatica\n")
                
                system("cls")
            case 5:
                system("cls")
                break
            case _:
                system("color 4")
                print("Opcion invalida")
                system("pause")
                system("cls")


def calculadora():
    AFDS = cargar_afds("AFDS.json")
    if verificarLongitud(1,AFDS):

        afd = Seleccionar(AFDS)
        if afd is None:
            return
        cadena = input("Digite una expresion Aritmetica : ")
        cadenaSimbolica = generar_cadena_simbólica(cadena,afd)
        tokens = lexemas(afd, cadena, cadenaSimbolica)

        parser = DescensoAritmeticas(tokens)



        if parser.analizar():
            parser2 = DescensoAritmeticasPostfija(tokens)
            postfija_simbolica = parser2.analizar()  # Por ejemplo: "D D + D /"

            postfija_real = convertir_postfija_simbolica_a_real(postfija_simbolica, tokens)
            print("\n\n\tPostfija real:", postfija_real)

            resultado = evaluar_postfija(postfija_real)
            print("\n\n\tResultado:", resultado)
            print("\n\n\tCadena válida ✅")
        else:
            print("\n\tCadena inválida ❌")



    else:
        system("color d")
        print("\n\n\tNO hay AFNS")

    system("pause")
    system("cls")

def gramaticasDegramaticas():

    cadena = input("Escribe tu gramática: ")  # Ej: S->L L D;L->D L|L;

    # 1. Convertir a cadena simbólica (si es necesario)
    cadenaSimbolica = generar_cadena_simbólica(cadena, AFD_GRAMATICA)

    # 2. Obtener tokens
    tokens = lexemas(AFD_GRAMATICA, cadena, cadenaSimbolica)  # lista de Lexema

    # 3. Crear parser y analizar
    parser = Gramatica(tokens)

    try:
        parser.analizar()
        print("Gramática válida ✅")

        #  Guardar en JSON si es válida
        guardar_gramatica(cadena)
        global GRAMATICAS
        GRAMATICAS = cargar_gramaticas()


        gramatica = construir_gramatica_desde_cadena(cadena)
        imprimir_gramatica(gramatica)

        no_terminales = set(gramatica.keys())
        terminales = set()
        system("color b")
        SimbolosTerminales_noTerminales(gramatica, terminales, no_terminales)




    except SyntaxError as e:
        print(f"\t\n\nGramática inválida : {e}\n\n")



def AnalisisLL1():
    AFDS = cargar_afds("AFDS.json")
    GRAMATICAS = cargar_gramaticas()
    #Verificar que exita al menos una gramatica y un AFD en el almacen para usar esta opcion
    if not verificarLongitud(1, GRAMATICAS):
        system("color 4")
        print("\n\n\tNo hay gramáticas. Por favor, crea una.")
        system("pause")

        return
    
    if not verificarLongitud(1,AFDS): 
        system("color 4")
        print("\n\n\tNo hay AFDS, Por favor, crea una.")
        system("pause")

        return

    seleccion = seleccionar_gramatica(GRAMATICAS)
    if seleccion is None:
        return
    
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
    first = First(gramatica)
    follow = Follow(gramatica, first, simbolo_inicial)
    tabla_ll1 = construir_tabla_LL1(gramatica, first, follow)
    system("color d")
    imprimir_conjuntos(first, "First")
    imprimir_conjuntos(follow, "Follow")
    system("pause")

    system("color E")
    imprimir_tabla_LL1(tabla_ll1)

    system("pause")

    AFD = Seleccionar(AFDS)  # Selección del AFD para la cadena sigma
    if AFD is None:
        return

    # Mapa de tokens simbólicos a enteros
    system("color E")
    mapa = asignarToken_Terminal(terminales)
    if mapa is None:
        return
    mapa["$"] = 0


    print("\n\n\tTokens asignados a los símbolos terminales:\n\n")
    for clave, valor in mapa.items():
        print(f"  {clave:<5} -> {valor:<5}")
    print("\n\n")

    
    
    while True:
        sigma = input("\nIngrese una cadena sigma: ")
        print("\n\n")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)

        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_numericos_sigma = [token.token for token in tokens_sigma]
        tokens_numericos_sigma.append(mapa["$"])  # Añadir fin de cadena

        tabla_tokens_final = convertir_terminales_a_tokens_en_tabla(tabla_ll1, mapa)

        print("\n\n\tTokens numéricos de la cadena a analizar:\n")
        print(f"\t{tokens_numericos_sigma}")
        print("\n\n\n")
        system("pause") 

        resultado = analizar_ll1(tokens_numericos_sigma, tabla_tokens_final, simbolo_inicial, mapa, sigma)
        print("\nResultado del análisis:", "✅ Cadena aceptada" if resultado else "❌ Error de análisis")

        dic = {'si': 1, 'no': 0}

        while True:  # Bucle interno para manejar respuesta "si" o "no"
            system("color E")
            pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas analizar otra cadena sigma\033[38;5;196m? \033[97msi / no\n\n>>"

            opcion = input(pregunta).strip().lower()

            try:
                if dic[opcion]:
                    system("cls")
                    break  # Sale del bucle interno para analizar otra cadena
                else:
                    system("color 4")
                    print("\nSaliendo del análisis LL(1)...")
                    return  # Sale completamente de la función
            except KeyError:
                system("color 4")  # Color rojo para error
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")


def AnalisisSLR():
    AFDS = cargar_afds("AFDS.json")
    GRAMATICAS = cargar_gramaticas()
    #Verificar que exita al menos una gramatica y un AFD en el almacen para usar esta opcion
    if not verificarLongitud(1, GRAMATICAS):
        system("color 4")
        print("\n\n\tNo hay gramáticas. Por favor, crea una.")
        system("pause")

        return
    
    if not verificarLongitud(1,AFDS): 
        system("color 4")
        print("\n\n\tNo hay AFDS, Por favor, crea una.")
        system("pause")

        return

    seleccion = seleccionar_gramatica(GRAMATICAS)
    if seleccion is None:
        return
    
    cadena_gramatica = seleccion["gramatica"]
    dic = {'si': 1, 'no': 0}


    gramatica = construir_gramatica_desde_cadena(cadena_gramatica)
    system("color 1")
    imprimir_gramatica(gramatica)
    system("pause")

    no_terminales = set(gramatica.keys())
    terminales = set()
    system("color b")

    SimbolosTerminales_noTerminales(gramatica,terminales,no_terminales)
    system("pause")
    simbolo_inicial = list(gramatica.keys())[0]

    first = First(gramatica)
    follow = Follow(gramatica,first,simbolo_inicial)

    afd_lr0 = construir_afd_lr0(gramatica)
    tabla_slr, producciones = construir_tabla_slr(afd_lr0, gramatica, follow, simbolo_inicial)

    if tabla_slr is None:
        return

    # Ahora sí puedes imprimir la tabla
    imprimir_tabla_lr(tabla_slr)
    



    while True:  # Bucle interno para manejar respuesta "si" o "no"
            system("color E")
            pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas imprimir el Automata LR0\033[38;5;196m? \033[97msi / no\n\n>>"

            opcion = input(pregunta).strip().lower()

            try:
                if dic[opcion]:
                    afd_lr0.mostrar_diagrama()
                    print("\n🔁 Estados del AFD LR(0):")
                    for idx, estado in enumerate(afd_lr0.estados):
                        print(f"\nEstado I{idx}:")
                        for item in estado:
                            A, alfa, beta = item
                            produccion = ' '.join(alfa + ['•'] + beta)
                            print(f"  {A} → {produccion}")
                    system("pause")
                    print("\n🔄 Transiciones:")
                    for (origen, simbolo), destino in afd_lr0.transiciones.items():
                        print(f"  I{origen} -- {simbolo} --> I{destino}")

                    


                    break  # Sale del bucle interno para analizar otra cadena
                else:
                    break
                
            except KeyError:
                system("color 4")  # Color rojo para error
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")

    system("color E")
    mapa = asignarToken_Terminal(terminales)
    if mapa is None:
        return
    mapa["$"] = 0

    AFD = Seleccionar(AFDS)  # Selección del AFD para la cadena sigma
    if AFD is None:
        return

    
    tabla_slr, producciones = construir_tabla_slr(afd_lr0, gramatica, follow, simbolo_inicial)
  
    
    #imprimir_tabla_slr(tabla_slr) #pausa
    #imprimir_tabla_lr(tabla_slr)

    print("\n\n\tTokens asignados a los símbolos terminales:\n\n")
    for clave, valor in mapa.items():
        print(f"  {clave:<5} -> {valor:<5}")
    print("\n\n")


    

    while True:
        sigma = input("\nIngrese una cadena sigma: ")
        print("\n\n")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)

        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_numericos_sigma = [token.token for token in tokens_sigma]
        tokens_numericos_sigma.append(mapa["$"  ])  # Añadir fin de cadena
        
        mapa_inverso = {v:k for k,v in mapa.items()}


        print("\n\n\tTokens numéricos de la cadena a analizar:\n")
        print(f"\t{tokens_numericos_sigma}")
        print("\n\n\n")
        system("pause") 

        entrada_simbolos = traducir_lexemas_a_simbolos(tokens_sigma, mapa_inverso)
        analizar_slr(tabla_slr, producciones, entrada_simbolos, mapa_inverso, tokens_sigma)

    

        while True:  # Bucle interno para manejar respuesta "si" o "no"
            system("color E")
            pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas analizar otra cadena sigma\033[38;5;196m? \033[97msi / no\n\n>>"

            opcion = input(pregunta).strip().lower()

            try:
                if dic[opcion]:
                    system("cls")
                    break  # Sale del bucle interno para analizar otra cadena
                else:
                    system("color 4")
                    print("\nSaliendo del análisis LL(1)...")
                    return  # Sale completamente de la función
            except KeyError:
                system("color 4")  # Color rojo para error
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")