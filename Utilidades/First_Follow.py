def First(gramatica):
    first = {nt: set() for nt in gramatica}

    # Añadir terminales como su propio FIRST si aparecen
    for producciones in gramatica.values():
        for produccion in producciones:
            for simbolo in produccion:
                if simbolo not in gramatica and simbolo != 'ε':
                    first[simbolo] = {simbolo}

    cambiado = True
    while cambiado:
        cambiado = False
        for nt in gramatica:
            for produccion in gramatica[nt]:
                i = 0
                agregar_epsilon = True
                anterior = first[nt].copy()  # <- Mover aquí
                while i < len(produccion):
                    simbolo = produccion[i]
                    simbolo_first = first.get(simbolo, {simbolo})
                    sin_epsilon = simbolo_first - {'ε'}

                    first[nt].update(sin_epsilon)

                    if 'ε' not in simbolo_first:
                        agregar_epsilon = False
                        break
                    i += 1

                if agregar_epsilon:
                    first[nt].add('ε')

                if first[nt] != anterior:
                    cambiado = True

    return first



def Follow(gramatica, first, simbolo_inicial):
    follow = {nt: set() for nt in gramatica}
    follow[simbolo_inicial].add('$')

    cambio = True
    while cambio:
        cambio = False
        for nt in gramatica:
            for produccion in gramatica[nt]:
                for i, simbolo in enumerate(produccion):
                    if simbolo in gramatica:
                        siguiente = produccion[ i +1:]
                        if siguiente:
                            first_siguiente = set()
                            for s in siguiente:
                                first_siguiente |= (first[s] - {'ε'})
                                if 'ε' not in first[s]:
                                    break
                            else:
                                first_siguiente.add('ε')
                            if not first_siguiente <= follow[simbolo]:
                                follow[simbolo] |= first_siguiente
                                cambio = True
                            if 'ε' in first_siguiente:
                                if not follow[nt] <= follow[simbolo]:
                                    follow[simbolo] |= follow[nt]
                                    cambio = True
                        else:
                            if not follow[nt] <= follow[simbolo]:
                                follow[simbolo] |= follow[nt]
                                cambio = True
    return follow

