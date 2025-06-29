from DescensoRecursivo.E_Aritmeticas import DescensoAritmeticas,DescensoAritmeticasPostfija,convertir_postfija_simbolica_a_real,evaluar_postfija
from Almacen.almacen import AFD_GRAMATICA,cargar_afds
from DescensoRecursivo.Gramatica_De_Gramaticas import Gramatica
from Utilidades.utilidades import verificarLongitud, Seleccionar, SimbolosTerminales_noTerminales
from Analizadores.AnalizadorLexico import generar_cadena_simbólica,lexemas
from Analizadores.AnalizadorLL1 import *
from Almacen.GuardarGramatica import *
from Utilidades.utilidades import seleccionar_gramatica,imprimir_gramatica,filtrar_tokens_relevantes
from Utilidades.First_Follow import *
from Analizadores.AnalizadorSLR import *
from AFDS_AFNS.AFD_LR0 import *
from AFDS_AFNS.AFD_LR1 import *
from Analizadores.AnalizadorLR1 import *
from Analizadores.AnalizadorLALR import *
from Utilidades.InterfazGraficas import  mostrar_interfaz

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
            
    \033[38;5;196m[\033[97m1\033[38;5;196m] \033[97mDescenso Recursivo calculadora
    \033[38;5;196m[\033[97m2\033[38;5;196m] \033[97mDescenso Recursivo gramaticas de gramaticas
    \033[38;5;196m[\033[97m3\033[38;5;196m] \033[97mAnalisis LL1
    \033[38;5;196m[\033[97m4\033[38;5;196m] \033[97mAnalisis SLR
    \033[38;5;196m[\033[97m5\033[38;5;196m] \033[97mAnalisis LR1
    \033[38;5;196m[\033[97m6\033[38;5;196m] \033[97mAnalisis LALR
    \033[38;5;196m[\033[97m7\033[38;5;196m] \033[97mRegresar al menú principal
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
                try: 
                    AnalisisLR1()
                except IndexError: 
                    system("color 5")
                    print("\n\t\tError al leer la gramatica\n")
            case 6:
                try: 
                    AnalisisLALR()
                except IndexError: 
                    system("color 5")
                    print("\n\t\tError al leer la gramatica\n")


            case 7:
                system("cls")
                break
            case _:
                system("color 4")
                print("Opcion invalida")
                system("pause")
                system("cls")


def calculadora():
    AFDS = cargar_afds("Almacen/AFDS.json")
    if verificarLongitud(1,AFDS):

        afd = Seleccionar(AFDS)
        if afd is None:
            return
        cadena = input("Digite una expresion Aritmetica : ")
        print("\n\t\tCadena Analizada Lexicamente\n\n")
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
    AFDS = cargar_afds("Almacen/AFDS.json")
    GRAMATICAS = cargar_gramaticas()
    #Verificar que exita al menos una gramatica y un AFD en el Almacen para usar esta opcion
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
        #sigma = input("\nIngrese una cadena sigma: ")
        sigma = mostrar_interfaz()
        if sigma is None:
            return
       
        print("\n\n")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)


        print("\n\t\tCadena Analizada Lexicamente\n\n")
        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_numericos_sigma = [token.token for token in tokens_sigma]
        tokens_numericos_sigma.append(mapa["$"])  # Añadir fin de cadena

        tokens_numericos_sigma = [token.token for token in tokens_sigma]
        tokens_numericos_sigma.append(mapa["$"])  # Añadir fin de cadena

        tokens_numericos_sigma = filtrar_tokens_relevantes(tokens_numericos_sigma, mapa.values())


        tabla_tokens_final = convertir_terminales_a_tokens_en_tabla(tabla_ll1, mapa)

        print("\n\n\tTokens numéricos de la cadena a analizar:\n")
        print(f"\t{tokens_numericos_sigma}")
        print("\n\n\n")
        system("pause")
        resultado = analizar_ll1(tokens_numericos_sigma, tabla_tokens_final, simbolo_inicial, mapa, sigma, tokens_sigma)
        #resultado = analizar_ll1(tokens_numericos_sigma, tabla_tokens_final, simbolo_inicial, mapa, sigma)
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
                    print("\n\tPulsa Enter para salir\n\n")
                    system("pause")
                    system("cls")
                    return  # Sale completamente de la función
            except KeyError:
                system("color 4")  # Color rojo para error
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")


def AnalisisSLR():
    AFDS = cargar_afds("Almacen/AFDS.json")
    GRAMATICAS = cargar_gramaticas()
    #Verificar que exita al menos una gramatica y un AFD en el Almacen para usar esta opcion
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
    imprimir_tabla_lr(tabla_slr)

    print("\n\n\tTokens asignados a los símbolos terminales:\n\n")
    for clave, valor in mapa.items():
        print(f"  {clave:<5} -> {valor:<5}")
    print("\n\n")


    

    while True:
        sigma = input("\nIngrese una cadena sigma: ")
        print("\n\n")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)

        print("\n\t\tCadena Analizada Lexicamente\n\n")

        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_numericos_sigma = [token.token for token in tokens_sigma]
        tokens_numericos_sigma.append(mapa["$"])  # Añadir fin de cadena
        
        tokens_numericos_sigma = filtrar_tokens_relevantes(tokens_numericos_sigma, mapa.values())

        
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
                    print("\n\tPulsa Enter para salir\n\n")
                    system("pause")
                    system("cls")
                    return  # Sale completamente de la funciónn
            except KeyError:
                system("color 4")  # Color rojo para error
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")

def AnalisisLR1():
    AFDS = cargar_afds("Almacen/AFDS.json")
    GRAMATICAS = cargar_gramaticas()

    if not verificarLongitud(1, GRAMATICAS):
        system("color 4")
        print("\n\n\tNo hay gramáticas. Por favor, crea una.")
        system("pause")
        return

    if not verificarLongitud(1, AFDS):
        system("color 4")
        print("\n\n\tNo hay AFDS. Por favor, crea uno.")
        system("pause")
        return

    seleccion = seleccionar_gramatica(GRAMATICAS)
    if seleccion is None:
        return

    cadena_gramatica = seleccion["gramatica"]
    gramatica = construir_gramatica_desde_cadena(cadena_gramatica)
    system("color 1")
    imprimir_gramatica(gramatica)
    system("pause")

    no_terminales = set(gramatica.keys())
    terminales = set()
    system("color b")
    SimbolosTerminales_noTerminales(gramatica, terminales, no_terminales)
    simbolo_inicial = list(gramatica.keys())[0]
    system("pause")

    first = First(gramatica)
    first["$"] = {"$"}

    estados, transiciones = items_LR1(gramatica, first, simbolo_inicial)
    accion, goto = construir_tabla_LR1(estados, transiciones, gramatica)

    if accion is None:
        return
    system("color 6")
    print("\n\tTabla LR(1)")
    imprimir_tabla_lr1_corta(accion, goto, gramatica)
    system("pause")

    dic = {'si': 1, 'no': 0}

    while True:
        system("color E")
        pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas imprimir el AFD LR(1)\033[38;5;196m? \033[97msi / no\n\n>>"
        opcion = input(pregunta).strip().lower()

        try:
            if dic[opcion]:
                afd = construir_afd_lr1(estados, transiciones)
                afd.mostrar_diagrama("afd_LR1")

                print("\n🔁 Estados del AFD LR(1):")
                for idx, estado in enumerate(afd.estados):
                    print(f"\nEstado I{idx}:")
                    for A, alfa, beta, a in estado:
                        prod = ' '.join(alfa + ('•',) + beta)
                        print(f"  {A} → {prod}, {a}")
                print("\n🔄 Transiciones:")
                for (origen, simbolo), destino in afd.transiciones.items():
                    print(f"  I{origen} -- {simbolo} --> I{destino}")
                system("pause")
                break
            else:
                break
        except KeyError:
            system("color 4")
            print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
            system("pause")

    # Preparar análisis de cadenas
    system("color E")
    mapa = asignarToken_Terminal(terminales)
    if mapa is None:
        return
    mapa["$"] = 0

    AFD = Seleccionar(AFDS)
    if AFD is None:
        return

    print("\n\n\tTokens asignados a los símbolos terminales:\n\n")
    for clave, valor in mapa.items():
        print(f"  {clave:<5} -> {valor:<5}")
    print("\n\n")

    while True:
        sigma = input("\nIngrese una cadena sigma: ")
        print("\n\n")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)
        system("color E")
        print("\n\t\tCadena Analizada Lexicamente\n\n")

        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_str = [token.lexema for token in tokens_sigma]
        tokens_simbolicos = [token.token for token in tokens_sigma] + [mapa["$"]]

        tokens_simbolicos = filtrar_tokens_relevantes(tokens_simbolicos, mapa.values())

        mapa_inverso = {v: k for k, v in mapa.items()}

        print("\n\n\tTokens numéricos de la cadena a analizar:\n")
        print(f"\t{tokens_simbolicos}")
        print("\n\n")
        system("pause")

        entrada_simbolos = traducir_lexemas_a_simbolos(tokens_sigma, mapa_inverso)
        resultado = analizar_lr1(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens_sigma)

        print("\nResultado del análisis:", "✅ Cadena aceptada" if resultado else "❌ Error de análisis")

        while True:
            system("color E")
            pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas analizar otra cadena sigma\033[38;5;196m? \033[97msi / no\n\n>>"
            opcion = input(pregunta).strip().lower()

            try:
                if dic[opcion]:
                    system("cls")
                    break
                else:
                    system("color 4")
                    print("\n\tPulsa Enter para salir\n\n")
                    system("pause")
                    system("cls")
                    return
            except KeyError:
                system("color 4")
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")


def AnalisisLALR():
    AFDS = cargar_afds("Almacen/AFDS.json")
    GRAMATICAS = cargar_gramaticas()

    if not verificarLongitud(1, GRAMATICAS):
        system("color 4")
        print("\n\n\tNo hay gramáticas. Por favor, crea una.")
        system("pause")
        return

    if not verificarLongitud(1, AFDS):
        system("color 4")
        print("\n\n\tNo hay AFDS. Por favor, crea uno.")
        system("pause")
        return

    seleccion = seleccionar_gramatica(GRAMATICAS)
    if seleccion is None:
        return

    cadena_gramatica = seleccion["gramatica"]
    gramatica = construir_gramatica_desde_cadena(cadena_gramatica)
    system("color 1")
    imprimir_gramatica(gramatica)
    system("pause")
    system("color b")
    no_terminales = set(gramatica.keys())
    terminales = set()
    SimbolosTerminales_noTerminales(gramatica, terminales, no_terminales)
    simbolo_inicial = list(gramatica.keys())[0]
    system("pause")

    first = First(gramatica)
    first["$"] = {"$"}

    estados_lr1, transiciones_lr1 = items_LR1(gramatica, first, simbolo_inicial)
    estados_lalr1, lr1_a_lalr1 = construir_estados_LALR1(estados_lr1)
    estados_lalr1, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, gramatica)


    if accion is None:
        return
    system("color 6")
    print("\n\tTabla LRLR")
    imprimir_tabla_lr1_corta(accion, goto, gramatica)
    system("pause")

    dic = {'si': 1, 'no': 0}

    while True:
        system("color E")
        pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas imprimir el AFD LALR(1)\033[38;5;196m? \033[97msi / no\n\n>>"
        opcion = input(pregunta).strip().lower()

        try:
            if dic[opcion]:
                afd = construir_afd_lalr1(estados_lr1, estados_lalr1, transiciones_lr1, lr1_a_lalr1)

                afd.mostrar_diagrama("afd_LALR1")
                print("\n🔁 Estados del AFD LALR(1):")
                for idx, estado in enumerate(afd.estados):
                    print(f"\nEstado I{idx}:")
                    for A, alfa, beta, a in estado:
                        prod = ' '.join(alfa + ('•',) + beta)
                        print(f"  {A} → {prod}, {a}")
                print("\n🔄 Transiciones:")
                for (origen, simbolo), destino in afd.transiciones.items():
                    print(f"  I{origen} -- {simbolo} --> I{destino}")
                system("pause")
                break
            else:
                break
        except KeyError:
            system("color 4")
            print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
            system("pause")

    # Análisis de cadenas
    system("color E")
    mapa = asignarToken_Terminal(terminales)
    if mapa is None:
        return
    mapa["$"] = 0

    AFD = Seleccionar(AFDS)
    if AFD is None:
        return

    print("\n\n\tTokens asignados a los símbolos terminales:\n\n")
    for clave, valor in mapa.items():
        print(f"  {clave:<5} -> {valor:<5}")
    print("\n\n")

    while True:
        sigma = input("\nIngrese una cadena sigma: ")
        print("\n\n")
        cadena_simbolica = generar_cadena_simbólica(sigma, AFD)

        print("\n\t\tCadena Analizada Lexicamente\n\n")
        tokens_sigma = lexemas(AFD, sigma, cadena_simbolica)
        tokens_str = [token.lexema for token in tokens_sigma]
        tokens_simbolicos = [token.token for token in tokens_sigma] + [mapa["$"]]

        tokens_simbolicos = filtrar_tokens_relevantes(tokens_simbolicos, mapa.values())

        mapa_inverso = {v: k for k, v in mapa.items()}

        print("\n\n\tTokens numéricos de la cadena a analizar:\n")
        print(f"\t{tokens_simbolicos}")
        print("\n\n")
        system("pause")

        entrada_simbolos = traducir_lexemas_a_simbolos(tokens_sigma, mapa_inverso)
        resultado = analizar_lalr(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens_sigma)

        print("\nResultado del análisis:", "✅ Cadena aceptada" if resultado else "❌ Error de análisis")

        while True:
            system("color E")
            pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas analizar otra cadena sigma\033[38;5;196m? \033[97msi / no\n\n>>"
            opcion = input(pregunta).strip().lower()

            try:
                if dic[opcion]:
                    system("cls")
                    break
                else:
                    system("color 4")
                    print("\n\tPulsa Enter para salir\n\n")
                    system("pause")
                    system("cls")
                    return
            except KeyError:
                system("color 4")
                print("\n\tOpción inválida. Escribe 'si' o 'no'.\n")
                system("pause")

