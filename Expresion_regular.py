
import Menu_Thomson as Thomson

#backend
def prefijos(expresion): #convertir la expresion a una notacion posfija
    precedencia = {'*':3,'+':3,'?':3,'.':2,'|':1}

    salida = []
    pila = []

    for char in expresion:
        if char.isalnum(): #si es un simbolo
            salida.append(char)

        elif char in precedencia:
            while pila and precedencia.get(pila[-1],0) >= precedencia[char]:
                salida.append(pila.pop())
            pila.append(char)
        elif char == '(':
            pila.append(char)
        elif char == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            pila.pop()

    while pila:
        salida.append(pila.pop())

    return "".join(salida)

def construir_AFN(expresion):
    """Construye un AFN desde una expresión regular en notación postfija"""
    expresion = prefijos(expresion)
    pila = []

    for char in expresion:
        if char.isalnum():  # AFN básico para un símbolo
            afn = Thomson.crear_Afn(char)
            afn.tipo = "BASICO"
            afn.operandos = [char]
            pila.append(afn)
        elif char == '.':  # Concatenación
            afn2 = pila.pop()
            afn1 = pila.pop()
            nuevo_afn = Thomson.operador_concatenacion(afn1, afn2)
            nuevo_afn.tipo = "CONCATENACION"
            nuevo_afn.operandos = [afn1, afn2]
            pila.append(nuevo_afn)
        elif char == '|':  # Unión
            afn2 = pila.pop()
            afn1 = pila.pop()
            nuevo_afn = Thomson.union_afn(afn1, afn2)
            nuevo_afn.tipo = "UNION"
            nuevo_afn.operandos = [afn1, afn2]
            pila.append(nuevo_afn)
        elif char == '*':  # Cerradura de Kleene
            afn = pila.pop()
            nuevo_afn = Thomson.cierre_kleene(afn)
            nuevo_afn.tipo = "KLEENE"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)
        elif char == '+':  # Cerradura positiva
            afn = pila.pop()
            nuevo_afn = Thomson.operador_mas(afn)
            nuevo_afn.tipo = "MAS"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)
        elif char == '?':  # Operador opcional
            afn = pila.pop()
            nuevo_afn = Thomson.operador_integorracion(afn)
            nuevo_afn.tipo = "OPCIONAL"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)

    return pila.pop()  # Al final solo queda un AFN en la pila




