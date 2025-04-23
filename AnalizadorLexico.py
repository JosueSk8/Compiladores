
from Menu_Thomson import verificarLongitud
from Menu_AFD import AFDS
from Menu_Thomson import Seleccionar
from os import system




class Lexema:
    def __init__(self, lexema, token, posicion):
        self.lexema = lexema
        self.token = token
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

    def procesarCadena(self, cadena):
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

        while True:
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

                    analizador = AnalizadorLexico(miAFD)
                    lexemas = analizador.procesarCadena(cadena)

                    print(f"Cadena σ: {cadena}")
                    print(Lexema.encabezado())
                    for lex in lexemas:
                        inicio = lex.posicion
                        fin = inicio + len(lex.lexema) - 1
                        print(f"| {lex.lexema:<20} | {lex.token:<10} | {f'{inicio}-{fin}':<10} |")

                    break
                case 2:
                    cadena_real = input("\nEscriba la cadena real:\n>> ")
                    system("cls")

                    cadena_simb = generar_cadena_simbólica(cadena_real, miAFD)
    
                    analizador = AnalizadorLexico(miAFD)
                    lexemas_simbolicos = analizador.procesarCadena(cadena_simb)


                    print(f"Cadena σ:  {cadena_real}")
                    print(Lexema.encabezado())
                    for lex in lexemas_simbolicos:
                        inicio = lex.posicion
                        fin = lex.posicion + len(lex.lexema) - 1
                        lex_real = cadena_real[inicio: fin + 1]
                        print(f"| {lex_real:<20} | {lex.token:<10} | {f'{inicio}-{fin}':<10} |")
                    break
                case _:
                    system("color 4")
                    print("\n\tOpcion invalida, vuelva a introducir una opcion\n\n")
                    system("pause")
                    system("cls")
    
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





