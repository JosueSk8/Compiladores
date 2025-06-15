
from os import system


def closure(I, gramatica):
    cerrado = I.copy()
    agregado = True

    while agregado:
        agregado = False
        nuevos_items = []

        for (A, alfa, beta) in cerrado:
            if beta and beta[0] in gramatica:
                B = beta[0]
                for produccion in gramatica[B]:
                    item = (B, [], produccion)
                    if item not in cerrado and item not in nuevos_items:
                        nuevos_items.append(item)
                        agregado = True

        cerrado.extend(nuevos_items)

    return cerrado

def mover(I, simbolo):
    resultado = []

    for (A, alfa, beta) in I:
        if beta and beta[0] == simbolo:
            resultado.append((A, alfa + [beta[0]], beta[1:]))

    return resultado

def ir_a(I, simbolo, gramatica):
    return closure(mover(I, simbolo), gramatica)


def construir_tabla_slr(afd_lr0, gramatica, follow, simbolo_inicial):
    tabla = {}
    producciones = []

    for nt in gramatica:
        for prod in gramatica[nt]:
            producciones.append((nt, prod))

    for estado_id, estado in enumerate(afd_lr0.estados):
        tabla[estado_id] = {}

        for A, alfa, beta in estado:
            rhs = alfa + beta
            punto = len(alfa)

            if punto == len(rhs):  # hay punto al final ⇒ reducción
                if A == simbolo_inicial:  # símbolo inicial aumentado 'Ep'
                    tabla[estado_id]['$'] = ('accept',)
                else:
                    prod_id = producciones.index((A, rhs))
                    for terminal in follow[A]:
                        if terminal in tabla[estado_id]:
                            print(f"⚠️ Conflicto en estado {estado_id}, símbolo {terminal}")
                        tabla[estado_id][terminal] = ('reduce', prod_id, A, rhs)
            else:
                simbolo = rhs[punto]
                destino = afd_lr0.transiciones.get((estado_id, simbolo))
                if destino is not None:
                    if simbolo in gramatica:  # No terminal
                        tabla[estado_id][simbolo] = ('goto', destino)
                    else:  # Terminal
                        tabla[estado_id][simbolo] = ('shift', destino)
    return tabla, producciones


def imprimir_tabla_slr(tabla):
    system("color d")
    print(f"\n{'Estado':<10} | {'Símbolo':<10} | {'Acción':<30}")
    print("-" * 50)
    for estado, acciones in tabla.items():
        for simbolo, accion in acciones.items():
            print(f"S{estado:<10} | {simbolo:<10} | {accion}")

    system("pause")

def analizar_slr(tabla, producciones, tokens, mapa_inverso):
    pila = [0]
    entrada = tokens + [0]  # agregar $ (token 0)
    puntero = 0

    print("\n🧪 Iniciando análisis SLR...")
    print(f"{'Pila':<30}{'Entrada':<30}{'Acción'}")
    print("-" * 80)

    while True:
        estado = pila[-1]
        token_actual = entrada[puntero]
        accion = tabla.get(estado, {}).get(token_actual)

        pila_str = ' '.join(str(x) for x in pila)
        entrada_str = ' '.join(mapa_inverso.get(tok, str(tok)) for tok in entrada[puntero:])
        print(f"{pila_str:<30}{entrada_str:<30}{accion}")

        if accion is None:
            print(f"\n❌ Error sintáctico: no hay acción para estado {estado} y símbolo '{mapa_inverso.get(token_actual, token_actual)}'")
            return False

        if accion[0] == 'shift':
            _, estado_siguiente = accion
            pila.append(token_actual)
            pila.append(estado_siguiente)
            puntero += 1

        elif accion[0] == 'reduce':
            _, prod_id, A, beta = accion
            elementos_a_sacar = 2 * len(beta)
            pila = pila[:-elementos_a_sacar]
            estado_actual = pila[-1]
            pila.append(A)
            goto_estado = tabla.get(estado_actual, {}).get(A)
            if goto_estado is None or goto_estado[0] != 'goto':
                print(f"\n❌ Error: no transición GOTO para estado {estado_actual} y símbolo {A}")
                return False
            pila.append(goto_estado[1])

        elif accion[0] == 'Aceptar':
            print("\n✅ Cadena aceptada por el análisis SLR.")
            return True
        
def traducir_lexemas_a_simbolos(lexs, mapa_inverso):
    simbolos = []
    for lex in lexs:
        simbolo = mapa_inverso.get(lex.token)
        if simbolo is not None:
            simbolos.append(simbolo)
    simbolos.append("$")
    return simbolos
