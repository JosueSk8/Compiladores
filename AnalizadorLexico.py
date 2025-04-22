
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


def AnalizarLexicamente():
    if verificarLongitud(1,AFDS):
        miAFD = Seleccionar(AFDS)
        cadena = input("Escriba la cadena al analizar:\n\n>>")

        analizador = AnalizadorLexico(miAFD)
        lexemas = analizador.procesarCadena(cadena)

        print(Lexema.encabezado())
        for lexema in lexemas:
            print(lexema)

    else:
        system("color 4")
        print("\n\tNo existe ningun AFD por el momento")
        system("pause")
        system("cls")




