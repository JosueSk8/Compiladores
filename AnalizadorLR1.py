from First_Follow import * 
from AFD_LR1 import *


class ItemLR1:
    def __init__(self, cabeza, antes_punto, despues_punto, lookahead):
        self.cabeza = cabeza
        self.antes_punto = antes_punto
        self.despues_punto = despues_punto
        self.lookahead = lookahead

    def __eq__(self, other):
        return (self.cabeza == other.cabeza and
                self.antes_punto == other.antes_punto and
                self.despues_punto == other.despues_punto and
                self.lookahead == other.lookahead)

    def __hash__(self):
        return hash((self.cabeza, tuple(self.antes_punto), tuple(self.despues_punto), self.lookahead))

    def __repr__(self):
        cadena = f"{self.cabeza} -> {' '.join(self.antes_punto)} • {' '.join(self.despues_punto)}, {self.lookahead}"
        return cadena


def calcular_first_de_cadena(cadena, first):
    resultado = set()
    for simbolo in cadena:
        resultado.update(first[simbolo] - {'ε'})
        if 'ε' not in first[simbolo]:
            break
    else:
        resultado.add('ε')
    return resultado


def cerradura_LR1(items_iniciales, gramatica, first):
    closure = set(items_iniciales)
    cambiando = True

    while cambiando:
        cambiando = False
        nuevos_items = set()

        for item in closure:
            if item.despues_punto:
                B = item.despues_punto[0]
                beta = item.despues_punto[1:]
                if B in gramatica:
                    lookaheads = calcular_first_de_cadena(beta + [item.lookahead], first)
                    for produccion in gramatica[B]:
                        for la in lookaheads:
                            nuevo = ItemLR1(B, [], produccion, la)
                            if nuevo not in closure:
                                nuevos_items.add(nuevo)
        if nuevos_items:
            closure.update(nuevos_items)
            cambiando = True

    return closure


def mover_LR1(items, simbolo):
    resultado = set()
    for item in items:
        if item.despues_punto and item.despues_punto[0] == simbolo:
            nuevo = ItemLR1(item.cabeza,
                            item.antes_punto + [simbolo],
                            item.despues_punto[1:],
                            item.lookahead)
            resultado.add(nuevo)
    return resultado


def ir_a_LR1(I, X, gramatica, first):
    return cerradura_LR1(mover_LR1(I, X), gramatica, first)


def obtener_simbolos(gramatica):
    simbolos = set()
    for cabeza in gramatica:
        for produccion in gramatica[cabeza]:
            simbolos.update(produccion)
    simbolos.update(gramatica.keys())
    return simbolos


def items_LR1(gramatica, first, simbolo_inicial):
    from collections import deque

    estados = []
    transiciones = {}

    # Item inicial: [Ep -> • E, $]
    item_inicial = ItemLR1(simbolo_inicial, [], gramatica[simbolo_inicial][0], '$')
    I0 = cerradura_LR1({item_inicial}, gramatica, first)

    estados.append(I0)
    cola = deque([I0])

    while cola:
        I = cola.popleft()
        for X in obtener_simbolos(gramatica):
            goto = ir_a_LR1(I, X, gramatica, first)
            if goto and goto not in estados:
                estados.append(goto)
                cola.append(goto)
            if goto:
                transiciones[(frozenset(I), X)] = goto

    return estados, transiciones

def construir_tabla_LR1(estados, transiciones, gramatica):
    accion = {}
    goto = {}

    producciones = []
    for cabeza in gramatica:
        for prod in gramatica[cabeza]:
            producciones.append((cabeza, prod))

    # ✅ Verificar que la gramática esté aumentada: Ep -> ...
    simbolo_inicial = list(gramatica.keys())[0]
    if len(gramatica[simbolo_inicial]) != 1 or len(gramatica[simbolo_inicial][0]) != 1:
        print(f"\n❌ ERROR: Tu símbolo inicial '{simbolo_inicial}' no parece ser una producción aumentada válida como: Ep → E")
        print("   Asegúrate de que la gramática comience con una producción única como 'Ep -> E'\n")
        import os
        os.system("pause")  # Solo funciona en Windows
        return None, None

    for i, estado in enumerate(estados):
        for item in estado:
            if item.despues_punto:
                simbolo = item.despues_punto[0]
                destino = transiciones.get((frozenset(estado), simbolo))
                if destino is not None:
                    j = estados.index(destino)
                    if simbolo not in gramatica:  # terminal
                        accion[(i, simbolo)] = ('shift', j)
                    else:
                        goto[(i, simbolo)] = j
            else:
                if item.cabeza == simbolo_inicial and item.lookahead == '$':
                    accion[(i, '$')] = ('accept',)
                else:
                    prod = (item.cabeza, item.antes_punto)
                    if prod in producciones:
                        accion[(i, item.lookahead)] = ('reduce', prod)
                    else:
                        print(f"\n❌ ERROR: La producción {item.cabeza} → {' '.join(item.antes_punto)} no está en la gramática.")
                        print("   Verifica que no falte alguna producción.")
                        import os
                        os.system("pause")
                        return None, None

    return accion, goto


def formatear_accion_corto(accion, goto=False, producciones=None):
    if goto:
        return f"→{accion}"
    if accion is None:
        return ""
    tipo = accion[0]
    if tipo == 'shift':
        return f"d{accion[1]}"
    elif tipo == 'reduce':
        cabeza, cuerpo = accion[1]
        if producciones:
            try:
                num = producciones.index((cabeza, cuerpo))
                return f"r{num}"
            except ValueError:
                return "r?"
        else:
            return "r"
    elif tipo == 'accept':
        return "acc"
    return ""

def obtener_lista_producciones(gramatica):
    lista = []
    for cabeza in gramatica:
        for produccion in gramatica[cabeza]:
            lista.append((cabeza, produccion))
    return lista




def imprimir_tabla_lr1_corta(accion, goto, gramatica):
    print("\n\tTabla LR(1)")
    producciones = obtener_lista_producciones(gramatica)

    # Recolectar todos los símbolos
    simbolos = set()
    for (_, simbolo) in accion.keys():
        simbolos.add(simbolo)
    for (_, simbolo) in goto.keys():
        simbolos.add(simbolo)

    # Clasificar
    terminales = sorted([s for s in simbolos if not s.isupper() and s != "$"])
    dolar = ["$"] if "$" in simbolos else []
    no_terminales = sorted([s for s in simbolos if s.isupper()])
    simbolos_ordenados = terminales + dolar + no_terminales

    col_width = 8
    encabezado = ["Estado"] + simbolos_ordenados

    print("=" * ((len(encabezado)) * (col_width + 1)))
    print("│ " + " │ ".join(f"{col:^{col_width}}" for col in encabezado) + " │")
    print("=" * ((len(encabezado)) * (col_width + 1)))

    estados = sorted(set(i for (i, _) in list(accion.keys()) + list(goto.keys())))
    for estado in estados:
        fila = [f"{estado:^{col_width}}"]
        for simbolo in simbolos_ordenados:
            valor = ""
            if (estado, simbolo) in accion:
                valor = formatear_accion_corto(accion[(estado, simbolo)], producciones=producciones)
            elif (estado, simbolo) in goto:
                valor = formatear_accion_corto(goto[(estado, simbolo)], goto=True)
            fila.append(f"{valor:^{col_width}}")
        print("│ " + " │ ".join(fila) + " │")

    print("=" * ((len(encabezado)) * (col_width + 1)))


def analizar_lr1(accion, goto, tokens, simbolo_inicial, mapa_inverso, lexemas_originales):
    pila = [0]
    entrada = tokens + ["$"]
    puntero = 0

    print("\n🧪 Iniciando análisis LR(1)...")
    print(f"{'Pila':<30}{'Entrada':<30}{'Acción'}")
    print("-" * 80)

    while True:
        estado = pila[-1]
        simbolo = entrada[puntero]
        accion_actual = accion.get((estado, simbolo))

        pila_str = ' '.join(str(x) for x in pila)
        entrada_str = ' '.join(lex.lexema for lex in lexemas_originales[puntero:]) + " $"
        print(f"{pila_str:<30}{entrada_str:<30}{accion_actual}")

        if accion_actual is None:
            print(f"\n❌ Error sintáctico: no hay acción para estado {estado} y símbolo '{simbolo}'")
            return False

        if accion_actual[0] == 'shift':
            _, estado_siguiente = accion_actual
            pila.append(simbolo)
            pila.append(estado_siguiente)
            puntero += 1

        elif accion_actual[0] == 'reduce':
            cabeza, produccion = accion_actual[1]
            longitud = len(produccion)
            elementos_a_sacar = 2 * longitud
            if elementos_a_sacar:
                pila = pila[:-elementos_a_sacar]

            estado_actual = pila[-1]
            pila.append(cabeza)
            siguiente_estado = goto.get((estado_actual, cabeza))

            if siguiente_estado is None:
                print(f"\n❌ Error: no hay transición GOTO para estado {estado_actual} y símbolo {cabeza}")
                return False

            pila.append(siguiente_estado)

        elif accion_actual[0] == 'accept':
            print("\n✅ Cadena aceptada por el análisis LR(1).")
            return True
