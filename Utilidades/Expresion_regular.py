from Menus import Menu_Thomson as Thomson


def construir_AFN(expresion):

    pila = []

    for char in expresion:
        if char.isalnum():  # símbolo literal
            afn = Thomson.crear_Afn(char)
            afn.tipo = "BASICO"
            afn.operandos = [char]
            pila.append(afn)
        elif char == '.':
            afn2 = pila.pop()
            afn1 = pila.pop()
            nuevo_afn = Thomson.operador_concatenacion(afn1, afn2)
            nuevo_afn.tipo = "CONCATENACION"
            nuevo_afn.operandos = [afn1, afn2]
            pila.append(nuevo_afn)
        elif char == '|':
            afn2 = pila.pop()
            afn1 = pila.pop()
            nuevo_afn = Thomson.union_afn(afn1, afn2)
            nuevo_afn.tipo = "UNION"
            nuevo_afn.operandos = [afn1, afn2]
            pila.append(nuevo_afn)
        elif char == '*':
            afn = pila.pop()
            nuevo_afn = Thomson.cierre_kleene(afn)
            nuevo_afn.tipo = "KLEENE"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)
        elif char == '+':
            afn = pila.pop()
            nuevo_afn = Thomson.operador_mas(afn)
            nuevo_afn.tipo = "MAS"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)
        elif char == '?':
            afn = pila.pop()
            nuevo_afn = Thomson.operador_integorracion(afn)
            nuevo_afn.tipo = "OPCIONAL"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)

    return pila.pop()

