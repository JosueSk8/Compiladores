
from utilidades import *
from os import system
from almacen import cargar_afds


TOKEN_TYPES = {
    10: "PUNTO Y COMA",
    20: "FLECHA",
    30: "OR",
    40: "SIMBOLO",
    50: "ESPACIO"

}


class Lexema:
    def __init__(self, lexema, token, posicion):
        self.lexema = lexema
        self.token = token
        self.tipo = TOKEN_TYPES.get(token, "DESCONOCIDO")  # ← Aquí se usa correctamente
        self.posicion = posicion


    def __str__(self):
        return f"| {self.lexema:<20} | {self.token:<10} | {self.posicion:<10} |"

    @staticmethod
    def encabezado():
        return (
            f"{'='*50}\n"
            f"| {'Lexema':<20} | {'Token':<10} | {'Posición':<10} |\n"
            f"{'-'*50}"
        )



class AnalizadorLexico:

    def __init__(self, afd):
        self.afd = afd

    def yylex(self, cadena):
        i = 0
        lexemas = []
        longitud = len(cadena)

        while i < longitud:
            if cadena[i] == '\n':
                i += 1
                continue  # Ignorar saltos de línea reales

            estado_actual = self.afd.estado_inicial
            j = i
            ultimo_estado_aceptacion = None
            posicion_ultimo = i

            while j < longitud:
                simbolo = cadena[j]

                # Buscar transición válida
                transicion_encontrada = False
                for trans in self.afd.transiciones_AFD:
                    if trans.origen == estado_actual and trans.simbolo == simbolo:
                        estado_actual = trans.destino
                        transicion_encontrada = True
                        if estado_actual.es_aceptacion:
                            ultimo_estado_aceptacion = estado_actual
                            posicion_ultimo = j + 1
                        break

                if not transicion_encontrada:
                    break

                j += 1

            # Acepta también ε si el estado inicial es de aceptación
            if ultimo_estado_aceptacion:
                lexema = cadena[i:posicion_ultimo]
                token = ultimo_estado_aceptacion.getToken()
                lexemas.append(Lexema(lexema, token, i))
                i = posicion_ultimo
            else:
                # Salta el error si es un salto de línea
                if cadena[i] == '\n':
                    i += 1
                    continue
                system("color 4")
                print(f"Error léxico en posición {i}: carácter inesperado '{cadena[i]}'")
                i += 1

        return lexemas


texto = """
    \033[38;5;226m[\033[97m1\033[38;5;226m] \033[97mUsar cadena simbolica (ej. DDD.D+LDLL)
    \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mUsar cadena real (ej. 123.4+Hola)
"""
pregunta = "\033[38;5;196m¿\033[97mCómo deseas ingresar la cadena\033[38;5;196m?"

def AnalizarLexicamente():
    AFDS = cargar_afds("AFDS.json")
    if verificarLongitud(1, AFDS):
        miAFD = Seleccionar(AFDS)
        if miAFD is None:
            return

        continuar = True
        while continuar:
            system("color E")
            
            print(f"\n\t{pregunta}\n")
            print(f"{texto}")
    
            try:
                entrada = input(">> ").strip()
    
                if entrada == "":
                    system("color 4")
                    print("\n\tSelección cancelada por el usuario.\n")
                    system("pause")
                    system("cls")
                    return None  # o break, según el contexto

                opcion = int(entrada)
            except ValueError:
                system("color 4")
                print("Error de entrada, digite un número entero")
                system("pause")
                system("cls")
                continue
            match opcion:
                case 1:
                    cadena = input("Ingrese la cadena:\n>> ")
                    system("cls")
                    analizarCadena(miAFD,cadena)
                    system("pause")
                    system("cls")

                case 2:
                    cadena_real = input("\nEscriba la cadena real:\n>> ")
                    system("cls")

                    cadena_simb = generar_cadena_simbólica(cadena_real, miAFD)
                    analizarCadenaConOriginal(miAFD, cadena_real, cadena_simb)
                    system("pause")
                    system("cls")


                case _:
                    system("color 4")
                    print("\n\tOpcion invalida, vuelva a introducir una opcion\n\n")
                    system("pause")
                    system("cls")

            continuar = repetir()
    
    else :
        system("color 4")
        print("\n\tNo existe ningún AFD por el momento")


"""def generar_cadena_simbólica(cadena, AFD):
    resultado = ""
    simbolos = list(AFD.alfabeto)  # evita duplicados

    for caracter in cadena:
        if caracter.isdigit() and 'D' in simbolos:
            resultado += 'D'
        elif caracter.isalpha() and 'L' in simbolos:
            resultado += 'L'
        elif caracter == ' ' and 'S' in simbolos:
            resultado += 'S'
        elif caracter == '\t' and 'T' in simbolos:
            resultado += 'T'
        elif caracter in simbolos:
            resultado += caracter
        else:
            resultado += caracter

    return resultado"""

def generar_cadena_simbólica(cadena, AFD):
    resultado = ""
    simbolos = set(AFD.alfabeto)  # set para búsquedas rápidas
    i = 0

    while i < len(cadena):
        # Detectar salto de línea como dos caracteres: \n
        if i + 1 < len(cadena) and cadena[i] == '\\' and cadena[i + 1] == 'n':
            if '\\' in simbolos and 'n' in simbolos:
                resultado += '\\n'
                i += 2
                continue

        c = cadena[i]

        if c.isdigit() and 'D' in simbolos:
            resultado += 'D'
        elif c.isalpha() and 'L' in simbolos:
            resultado += 'L'
        elif c == ' ' and 'S' in simbolos:
            resultado += 'S'
        elif c == '\t' and 'T' in simbolos:
            resultado += 'T'
        elif c in simbolos:
            resultado += c
        else:
            resultado += c  # dejar tal cual si no se reconoce

        i += 1

    return resultado



def analizarCadena(AFD, cadena):
    analizador = AnalizadorLexico(AFD)
    lexemas = analizador.yylex(cadena)

    # Generar mapa de colores para lexemas y errores
    mapa_colores, colores_usados = generar_mapa_colores(cadena, lexemas)

    # Mostrar cadena con colores
    print(f"Cadena σ: ", end="")
    for i, caracter in enumerate(cadena):
        print(f"{mapa_colores[i]}{caracter}{reset}", end="")
    print()

    # Mostrar tabla con lexemas válidos (sin errores)
    print(Lexema.encabezado())
    for idx, lex in enumerate(lexemas):
        inicio = lex.posicion
        fin = inicio + len(lex.lexema) - 1
        lex_real = cadena[inicio: fin + 1]
        color = colores_usados[idx]
        print(f"{color}| {lex_real:<20} | {lex.token:<10} | {f'{inicio}-{fin}':<10} |{reset}")


def analizarCadenaConOriginal(AFD, cadena_real, cadena_simb):
    analizador = AnalizadorLexico(AFD)
    lexemas = analizador.yylex(cadena_simb)

    # Mapa de colores basado en la simbólica, pero aplicado a la real
    mapa_colores, colores_usados = generar_mapa_colores(cadena_simb, lexemas)

    print("Cadena σ: ", end="")
    for i, caracter in enumerate(cadena_real):
        print(f"{mapa_colores[i]}{caracter}{reset}", end="")
    print()

    print(Lexema.encabezado())
    for idx, lex in enumerate(lexemas):
        inicio = lex.posicion
        fin = inicio + len(lex.lexema) - 1
        lex_real = cadena_real[inicio: fin + 1]
        color = colores_usados[idx]
        print(f"{color}| {lex_real:<20} | {lex.token:<10} | {f'{inicio}-{fin}':<10} |{reset}")

def lexemas(AFD, cadena_real, cadena_simb, mostrar=True):
    analizador = AnalizadorLexico(AFD)
    lexema = analizador.yylex(cadena_simb)

    # Para cada token, reemplazar lexema simbólico por el lexema real
    for lex in lexema:
        inicio = lex.posicion
        fin = inicio + len(lex.lexema) - 1
        lex.lexema = cadena_real[inicio:fin+1]  # Aquí actualizamos el lexema al valor original

    # Mapa de colores basado en la simbólica, pero aplicado a la real
    mapa_colores, colores_usados = generar_mapa_colores(cadena_simb, lexema)

    if mostrar:
        print("Cadena σ: ", end="")
        for i, caracter in enumerate(cadena_real):
            print(f"{mapa_colores[i]}{caracter}{reset}", end="")
        print()

        print(Lexema.encabezado())
        for idx, lex in enumerate(lexema):
            inicio = lex.posicion
            fin = inicio + len(lex.lexema) - 1
            color = colores_usados[idx]
            print(f"{color}| {lex.lexema:<20} | {lex.token:<10} | {f'{inicio}-{fin}':<10} |{reset}")

    return lexema



def generar_mapa_colores(cadena, lexemas):
    mapa = [''] * len(cadena)
    colores_usados = []

    for idx, lex in enumerate(lexemas):
        color = colores[idx % len(colores)]
        colores_usados.append(color)
        inicio = lex.posicion
        fin = inicio + len(lex.lexema)
        for i in range(inicio, fin):
            mapa[i] = color

    for i in range(len(mapa)):
        if mapa[i] == '':
            mapa[i] = "\033[41m\033[97m"  # Fondo rojo, texto blanco

    return mapa, colores_usados


def repetir():
    dic = {"yes":1,"no":0}
    pregunta = "\t\n\n\033[38;5;196m¿\033[97mDeseas analizar otra cadena\033[38;5;196m? \033[97myes / no\n\n>>"

    while True:
        respueta = input(pregunta).strip().lower()
        if respueta in dic:
            system("cls")   
            return dic[respueta]
        else:
            system("color 4")
            print("\nError, escribe 'yes'o 'no'")
            system("pause")
            system("cls")
