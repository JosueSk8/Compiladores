from AFDS_AFNS.AFD_LALR import *
from Analizadores.AnalizadorLR1 import ItemLR1
from collections import defaultdict
from os import system


def construir_afd_lalr1(estados_lr1, estados_lalr1, transiciones_lr1, lr1_a_lalr1):
    afd = AFD_LR1()
    conjunto_a_idx = {}

    # Agregar estados fusionados al AFD
    for idx, estado in enumerate(estados_lalr1):
        conjunto_items = set()
        for item in estado:
            conjunto_items.add((item.cabeza, tuple(item.antes_punto), tuple(item.despues_punto), item.lookahead))
        id_estado = afd.agregar_estado(conjunto_items)
        conjunto_a_idx[idx] = id_estado

    # Usar los estados LR(1) originales para mapear transiciones a los índices LALR(1)
    for (lr1_origen, simbolo), lr1_destino in transiciones_lr1.items():
        origen_idx = lr1_a_lalr1[estados_lr1.index(lr1_origen)]
        destino_idx = lr1_a_lalr1[estados_lr1.index(lr1_destino)]
        afd.agregar_transicion(origen_idx, simbolo, destino_idx)

    return afd


def construir_estados_LALR1(estados_LR1):
    grupos = defaultdict(list)
    for idx, estado in enumerate(estados_LR1):
        nucleo = frozenset((item.cabeza, tuple(item.antes_punto), tuple(item.despues_punto)) for item in estado)
        grupos[nucleo].append((idx, estado))

    estados_LALR1 = []
    lr1_a_lalr1 = {}

    for items_similares in grupos.values():
        fusion = {}
        for idx, estado in items_similares:
            for item in estado:
                clave = (item.cabeza, tuple(item.antes_punto), tuple(item.despues_punto))
                fusion.setdefault(clave, set()).add(item.lookahead)

        nuevo_estado = set()
        for (cabeza, alfa, beta), lookaheads in fusion.items():
            for la in lookaheads:
                nuevo_estado.add(ItemLR1(cabeza, list(alfa), list(beta), la))

        nuevo_idx = len(estados_LALR1)
        estados_LALR1.append(nuevo_estado)

        for idx, _ in items_similares:
            lr1_a_lalr1[idx] = nuevo_idx

    return estados_LALR1, lr1_a_lalr1

def construir_tabla_LALR1(estados_LR1, transiciones_LR1, gramatica):
    accion = {}
    goto = {}

    estados_LALR1, lr1_a_lalr1 = construir_estados_LALR1(estados_LR1)
    producciones = [(A, prod) for A in gramatica for prod in gramatica[A]]
    simbolo_inicial = list(gramatica.keys())[0]

    # Verificar que la gramática esté aumentada
    if len(gramatica[simbolo_inicial]) != 1 or len(gramatica[simbolo_inicial][0]) != 1:
        system("color 4")
        print(f"\n❌ ERROR: Tu símbolo inicial '{simbolo_inicial}' no parece ser una producción aumentada válida como: Ep → E")
        print("   Asegúrate de que la gramática comience con una producción única como 'Ep -> E'\n")
        system("pause")
        system("cls")
        return None, None, None

    for i, estado in enumerate(estados_LR1):
        nuevo_i = lr1_a_lalr1[i]
        for item in estado:
            if item.despues_punto:
                simbolo = item.despues_punto[0]
                destino = transiciones_LR1.get((frozenset(estado), simbolo))
                if destino is not None:
                    j = lr1_a_lalr1[estados_LR1.index(destino)]
                    if simbolo not in gramatica:
                        accion[(nuevo_i, simbolo)] = ('Cambio', j)
                    else:
                        goto[(nuevo_i, simbolo)] = j
            else:
                if item.cabeza == simbolo_inicial and item.lookahead == '$':
                    accion[(nuevo_i, '$')] = ('Aceptar',)
                else:
                    prod = (item.cabeza, item.antes_punto)
                    if prod in producciones:
                        accion[(nuevo_i, item.lookahead)] = ('Reducir', prod)
                    else:
                        print(f"\n❌ ERROR: La producción {item.cabeza} → {' '.join(item.antes_punto)} no está en la gramática.")
                        print("   Verifica que no falte alguna producción.")
                        import os
                        os.system("pause")
                        return None, None, None

    return estados_LALR1, accion, goto


def analizar_lalrHoc5(accion, goto, entrada_con_lexema, simbolo_inicial):
    pila = [0]
    entrada = entrada_con_lexema + [('$', '$')]
    puntero = 0
    arboles = []

    print("\n🧪 Iniciando análisis LALR...")
    print(f"{'Pila':<30}{'Entrada':<30}{'Acción'}")
    print("-" * 80)

    # Pila de lexemas (para mostrar la pila con palabras reales)
    pila_lex = ['0']

    while True:
        if puntero >= len(entrada):
            print("❌ Error: puntero fuera de rango de entrada")
            return False, None

        estado = pila[-1]
        simbolo, lexema = entrada[puntero]
        accion_actual = accion.get((estado, simbolo))

        entrada_str = ' '.join(lex for _, lex in entrada[puntero:])
        pila_str = ' '.join(pila_lex)
        print(f"{pila_str:<30}{entrada_str:<30}{accion_actual}")

        if accion_actual is None:
            print(f"\n❌ Error sintáctico: no hay acción para estado {estado} y símbolo '{simbolo}'")
            return False, None

        if accion_actual[0] == 'Cambio':
            _, estado_siguiente = accion_actual
            pila.append(simbolo)
            pila.append(estado_siguiente)

            # Guardar lexema real para mostrar en la pila visible
            pila_lex.append(lexema)
            pila_lex.append(str(estado_siguiente))

            # Agregar nodo hoja
            nodo = {"nodo": simbolo, "valor": lexema}
            arboles.append(nodo)
            puntero += 1

        elif accion_actual[0] == 'Reducir':
            cabeza, produccion = accion_actual[1]
            elementos_a_sacar = 2 * len(produccion)

            if elementos_a_sacar > 0:
                pila = pila[:-elementos_a_sacar]
                pila_lex = pila_lex[:-elementos_a_sacar]

            estado_actual = pila[-1]
            pila.append(cabeza)
            siguiente_estado = goto.get((estado_actual, cabeza))
            if siguiente_estado is None:
                print(f"\n❌ Error: no hay transición GOTO para estado {estado_actual} y símbolo {cabeza}")
                return False, None

            pila.append(siguiente_estado)
            pila_lex.append(cabeza)
            pila_lex.append(str(siguiente_estado))

            print(f"🔁 Reducción: {cabeza} → {' '.join(produccion)}")
            print(f"[DEBUG] Nodos en pila de árboles: {len(arboles)}, Producción: {produccion}")

            # Construcción de subárbol
            if produccion == ['ε']:
                nodo = {"nodo": cabeza}
            else:
                hijos = []
                for _ in produccion:
                    if not arboles:
                        print(f"❌ ERROR: pila de árboles vacía al reducir {cabeza} → {produccion}")
                        return False, None
                    hijos.insert(0, arboles.pop())
                nodo = {"nodo": cabeza, "hijos": hijos}

            arboles.append(nodo)

        elif accion_actual[0] == 'Aceptar':
            print("\n✅ Cadena aceptada por el análisis LALR(1).")
            if len(arboles) != 1:
                print(f"❌ Error: al finalizar se esperaba un solo árbol, pero hay {len(arboles)}")
                return False, None
            return True, arboles[0]





def analizar_lalr(accion, goto, tokens, simbolo_inicial, mapa_inverso, lexemas_originales):
    pila = [0]
    entrada = tokens + ["$"]
    puntero = 0

    print("\n🧪 Iniciando análisis LALR...")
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

        if accion_actual[0] == 'Cambio':
            _, estado_siguiente = accion_actual
            pila.append(simbolo)
            pila.append(estado_siguiente)
            puntero += 1

        elif accion_actual[0] == 'Reducir':
            cabeza, produccion = accion_actual[1]
            longitud = len(produccion)
            elementos_a_sacar = 2 * longitud
            if elementos_a_sacar > 0:
                pila = pila[:-elementos_a_sacar]

            estado_actual = pila[-1]
            pila.append(cabeza)

            siguiente_estado = goto.get((estado_actual, cabeza))
            if siguiente_estado is None:
                print(f"\n❌ Error: no hay transición GOTO para estado {estado_actual} y símbolo {cabeza}")
                return False

            pila.append(siguiente_estado)

            print(f"🔁 Reducción: {cabeza} → {' '.join(produccion)}")

        elif accion_actual[0] == 'Aceptar':
            print("\n✅ Cadena aceptada por el análisis LALR(1).")
            return True
