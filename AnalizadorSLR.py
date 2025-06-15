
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

    # Agregar todas las producciones de la gramática a la lista
    for A in gramatica:
        for prod in gramatica[A]:
            producciones.append((A, prod))

    # Verificación preventiva: ¿existe el símbolo inicial aumentado?
    if simbolo_inicial not in gramatica:
        print(f"\n❌ ERROR: El símbolo inicial '{simbolo_inicial}' no está en la gramática.")
        print("   Deberías agregar una producción aumentada como: 'Ep -> E'")
        system("pause")
        return None, None  # O puedes usar raise para detener el programa

    for estado_id, estado in enumerate(afd_lr0.estados):
        tabla[estado_id] = {}

        for A, alfa, beta in estado:
            rhs = alfa + beta
            punto = len(alfa)

            if punto == len(rhs):  # Punto al final ⇒ reducción
                if A == simbolo_inicial:
                    tabla[estado_id]['$'] = ('Aceptar',)
                else:
                    try:
                        prod_id = producciones.index((A, rhs))
                    except ValueError:
                        system("color 4")
                        print(f"\n❌ ERROR: La producción {A} → {' '.join(rhs)} no se encontró en la gramatica.")
                        print("   Es posible que falte la producción aumentada en tu gramática.")
                        print("   Revisa y asegúrate de incluir algo como: Ep -> E\n\n")
                        system("pause")
                        return None,None  # Saltamos esta producción en lugar de tronar
                    for terminal in follow[A]:
                        if terminal in tabla[estado_id]:
                            print(f"⚠️ Conflicto en estado {estado_id}, símbolo {terminal}")
                        tabla[estado_id][terminal] = ('Reducir', prod_id, A, rhs)
            else:
                simbolo = rhs[punto]
                destino = afd_lr0.transiciones.get((estado_id, simbolo))
                if destino is not None:
                    if simbolo in gramatica:  # No terminal
                        tabla[estado_id][simbolo] = ('go to', destino)
                    else:  # Terminal
                        tabla[estado_id][simbolo] = ('Cambio', destino)

    return tabla, producciones



def imprimir_tabla_slr(tabla):
    system("color d")
    print(f"\n{'Estado':<10} | {'Símbolo':<10} | {'Acción':<30}")
    print("-" * 50)
    for estado, acciones in tabla.items():
        for simbolo, accion in acciones.items():
            print(f"S{estado:<10} | {simbolo:<10} | {accion}")

    system("pause")

def analizar_slr(tabla, producciones, tokens, mapa_inverso, lexemas_originales):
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

        # Mostrar pila
        pila_str = ' '.join(str(x) for x in pila)

        # Mostrar entrada real (lexema)
        entrada_str = ' '.join(
            lex.lexema for lex in lexemas_originales[puntero:]
        ) + " $"

        print(f"{pila_str:<30}{entrada_str:<30}{accion}")

        if accion is None:
            print(f"\n❌ Error sintáctico: no hay acción para estado {estado} y símbolo '{mapa_inverso.get(token_actual, token_actual)}'")
            return False

        if accion[0] == 'Cambio':
            _, estado_siguiente = accion
            pila.append(token_actual)
            pila.append(estado_siguiente)
            puntero += 1

        elif accion[0] == 'Reducir':
            _, prod_id, A, beta = accion
            elementos_a_sacar = 2 * len(beta)
            pila = pila[:-elementos_a_sacar]
            estado_actual = pila[-1]
            pila.append(A)
            goto_estado = tabla.get(estado_actual, {}).get(A)
            if goto_estado is None or goto_estado[0] != 'go to':
                print(f"\n❌ Error: no transición go to para estado {estado_actual} y símbolo {A}")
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

def formatear_accion(accion):
    if isinstance(accion, tuple):
        if accion[0] == 'd' or accion[0] == 'Cambio':
            return f"d{accion[1]}"
        elif accion[0] == 'r' or accion[0] == 'Reducir':
            return f"r{accion[1]}"
        elif accion[0] == 'go to':
            return f"→{accion[1]}"
        elif accion[0] == 'Aceptar':
            return 'acc'
    elif accion == 'acc' or accion == 'Aceptar':
        return 'acc'
    return str(accion) if accion else ""
def formatear_accion(accion):
    if isinstance(accion, tuple):
        if accion[0] == 'd' or accion[0] == 'Cambio':
            return f"d{accion[1]}"
        elif accion[0] == 'r' or accion[0] == 'Reducir':
            return f"r{accion[1]}"
        elif accion[0] == 'go to':
            return f"→{accion[1]}"
        elif accion[0] == 'Aceptar':
            return 'acc'
    elif accion == 'acc' or accion == 'Aceptar':
        return 'acc'
    return str(accion) if accion else ""

def imprimir_tabla_lr(tabla_slr):
    print("\n📘 Tabla LR(0)\n")

    # Extraer todos los símbolos presentes
    simbolos = set()
    for estado in tabla_slr:
        simbolos.update(tabla_slr[estado].keys())

    # Clasificar
    terminales = sorted([s for s in simbolos if not s.isupper() and s != "$"])
    dolar = ["$"] if "$" in simbolos else []
    no_terminales = sorted([s for s in simbolos if s.isupper()])
    simbolos_ordenados = terminales + dolar + no_terminales

    # Anchura fija para cada celda
    col_width = 8

    # Encabezado
    encabezado = ["Estado"] + simbolos_ordenados
    print("=" * ((len(encabezado)) * (col_width + 1)))
    print("│ " + " │ ".join(f"{col:^{col_width}}" for col in encabezado) + " │")
    print("=" * ((len(encabezado)) * (col_width + 1)))

    # Filas
    for estado in sorted(tabla_slr.keys()):
        fila = [f"{estado:^{col_width}}"]
        for simbolo in simbolos_ordenados:
            accion = tabla_slr[estado].get(simbolo, "")
            accion_formateada = formatear_accion(accion)
            fila.append(f"{accion_formateada:^{col_width}}")
        print("│ " + " │ ".join(fila) + " │")

    print("=" * ((len(encabezado)) * (col_width + 1)))
