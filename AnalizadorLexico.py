
from Menu_Thomson import verificarLongitud
from Menu_AFD import AFDS
from Menu_Thomson import Seleccionar

from os import system

colores = [
    "\033[91m",  # Rojo
    "\033[92m",  # Verde
    "\033[93m",  # Amarillo
    "\033[94m",  # Azul
    "\033[95m",  # Magenta
    "\033[96m",  # Cian
    "\033[97m",  # Blanco brillante
    "\033[90m",  # Gris
    "\033[38;5;208m",  # Naranja
    "\033[38;5;226m",  # Amarillo neón
    "\033[38;5;51m",   # Azul celeste
    "\033[38;5;202m",  # Naranja oscuro
    "\033[38;5;118m",  # Verde fosforescente
    "\033[38;5;201m",  # Rosa fuerte
    "\033[38;5;39m",   # Azul eléctrico
    "\033[38;5;160m",  # Rojo fuego
    "\033[38;5;127m",  # Magenta claro
    "\033[38;5;33m",   # Azul petróleo
    "\033[38;5;82m",   # Verde menta
    "\033[38;5;225m"   # Lavanda
]

reset = "\033[0m"


class Lexema:
    def __init__(self, lexema, token, posicion, valor=None):
        self.lexema = lexema
        self.token = token
        self.posicion = posicion
        self.valor = valor if valor is not None else lexema  # por defecto, valor = lexema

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

            if ultimo_estado_aceptacion:
                lexema = cadena[i:posicion_ultimo]
                token = ultimo_estado_aceptacion.getToken()
                lexemas.append(Lexema(lexema, token, i))
                i = posicion_ultimo
            else:
                system("color 4")
                print(f"Error léxico en posición {i}: carácter inesperado '{cadena[i]}'")
                i += 1  # Avanza para no quedarse en bucle infinito

        return lexemas



texto = """
    \033[38;5;226m[\033[97m1\033[38;5;226m] \033[97mUsar cadena simbolica (ej. DDD.D+LDLL)
    \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mUsar cadena real (ej. 123.4+Hola)
"""
pregunta = "\033[38;5;196m¿\033[97mCómo deseas ingresar la cadena\033[38;5;196m?"

def AnalizarLexicamente():
    if verificarLongitud(1, AFDS):
        miAFD = Seleccionar(AFDS)

        continuar = True
        while continuar:
            system("color E")
            
            print(f"\n\t{pregunta}\n")
            print(f"{texto}")
    
            try:
            
                opcion = int(input(">> "))
            except ValueError:
                system("color 4")
                print("Error de entrada, digite un numero entero")
                system("pause")
                system("cls")
                continue
            match opcion:
                case 1:
                    cadena = input("Ingrese la cadena:\n>> ")
                    system("cls")
                    analizarCadena(miAFD,cadena)

                case 2:
                    cadena_real = input("\nEscriba la cadena real:\n>> ")
                    system("cls")

                    cadena_simb = generar_cadena_simbólica(cadena_real, miAFD)
                    analizarCadenaConOriginal(miAFD, cadena_real, cadena_simb)



                case _:
                    system("color 4")
                    print("\n\tOpcion invalida, vuelva a introducir una opcion\n\n")
                    system("pause")
                    system("cls")

            continuar = repetir()
    
    else :
        system("color 4")
        print("\n\tNo existe ningún AFD por el momento")


def generar_cadena_simbólica(cadena, AFD):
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



def lexemas_directo(AFD, cadena_real, mostrar=True):
    analizador = AnalizadorLexico(AFD)
    lexemas = analizador.yylex(cadena_real)  # usamos la cadena original directamente

    if mostrar:
        print("Cadena σ: ", end="")
        posicion = 0
        for lex in lexemas:
            inicio = lex.posicion
            fin = inicio + len(lex.lexema) - 1
            print(f"\033[96m{cadena_real[inicio:fin+1]}\033[0m", end="")  # color cian
        print()

        print(Lexema.encabezado())
        for lex in lexemas:
            inicio = lex.posicion
            fin = inicio + len(lex.lexema) - 1
            print(f"\033[93m| {lex.lexema:<20} | {lex.token:<10} | {f'{inicio}-{fin}':<10} |\033[0m")

    return lexemas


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
            return dic[respueta]
        else:
            system("color 4")
            print("\nError, escribe 'yes'o 'no'")
            system("pause")
            system("cls")
