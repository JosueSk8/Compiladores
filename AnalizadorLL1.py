from AnalizadorLexico import *
from Gramatica_De_Gramaticas import Gramatica
from almacen import AFD_GRAMATICA,ER
from First_Follow import *


def construir_tabla_LL1(gramatica, first, follow):
    tabla = {nt: {} for nt in gramatica}

    for nt, producciones in gramatica.items():
        for produccion in producciones:
            primeros = set()
            if produccion[0] == 'ε':
                primeros = follow[nt]
            else:
                for simbolo in produccion:
                    primeros |= (first[simbolo] - {'ε'})
                    if 'ε' not in first[simbolo]:
                        break
                else:
                    primeros |= follow[nt]
            for terminal in primeros:
                if terminal in tabla[nt]:
                    print(f"¡Conflicto en la tabla para {nt}, {terminal}!")
                tabla[nt][terminal] = produccion
    return tabla


def construir_gramatica_desde_cadena(cadena):
    gramatica = {}
    reglas = cadena.strip().split(";")
    for regla in reglas:
        if not regla:
            continue
        izquierda, derecha = regla.split("->")
        producciones = derecha.split("|")
        izquierda = izquierda.strip()
        if izquierda not in gramatica:
            gramatica[izquierda] = []
        for produccion in producciones:
            simbolos = produccion.strip().split()
            if len(simbolos) == 1 and simbolos[0] == 'ε':
                gramatica[izquierda].append(['ε'])
            else:
                gramatica[izquierda].append(simbolos)
    return gramatica


def extraer_simbolos(tokens):
    terminales = set()
    no_terminales = set()
    es_izquierda = True

    for token in tokens:
        lexema = token.lexema
        tipo_token = token.token

        if tipo_token == 40:
            if es_izquierda:
                no_terminales.add((lexema, tipo_token))
            else:
                terminales.add((lexema, tipo_token))
        elif tipo_token == 20:  # ->
            es_izquierda = False
        elif tipo_token == 10:  # ;
            es_izquierda = True
        else:
            terminales.add((lexema, tipo_token))

    return sorted(no_terminales), sorted(terminales)

def mostrar_tabla_simbolos(simbolos, tipo):
    print("="*45)
    print(f"| {'Símbolo':^10} | {'Token':^7} | {'Tipo':^15} |")
    print("-"*45)
    for simbolo, token in simbolos:
        print(f"| {simbolo:^10} | {token:^7} | {tipo:^15} |")
    print("="*45)


def asignarToken_Terminal(terminales):
    """
    Solicita al usuario que asigne un token numérico a cada símbolo terminal dinámico.

    Args:
        terminales (list): Lista de símbolos terminales.

    Returns:
        dict: Diccionario con el mapeo {terminal: token}
    """
    mapa = {}
    print("Asigna un token numérico a cada símbolo terminal:")

    for terminal in terminales:
        while True:
            try:
                token = int(input(f"Token para '{terminal}': "))
                if token in mapa.values():
                    print("⚠️ Ese token ya fue asignado. Usa un valor diferente.")
                    continue
                mapa[terminal] = token
                break
            except ValueError:
                print("❌ Entrada inválida. Por favor, ingresa un número entero.")

    return mapa

#Pruebas


cadena = """E -> T Ep; Ep -> OR T Ep|epsilon; T -> C Tp; Tp -> conc C Tp | epsilon; C-> F Cp; Cp -> CerrPos Cp | CerrKleen Cp | Opc Cp | epsilon; F-> ParIzq E ParDer | simb;"""
cadenaSimbolica = generar_cadena_simbólica(cadena, AFD_GRAMATICA)

print("Analizando la gramatica")
tokens = lexemas(AFD_GRAMATICA, cadena, cadenaSimbolica)




parser = Gramatica(tokens)


parser.analizar()



gramatica = construir_gramatica_desde_cadena(cadena)
print(gramatica)
for l,v in gramatica.items():
    print(f"{l} -> {v}")

no_terminales = set(gramatica.keys())
terminales = set()

for reglas in gramatica.values():
    for produccion in reglas:
        for simbolo in produccion:
            if simbolo not in no_terminales and simbolo != 'epsilon':
                terminales.add(simbolo)

# Impresión de tablas
print("=" * 45)
print("|  Símbolo   |     Tipo         |")
print("-" * 45)
for nt in sorted(no_terminales):
    print(f"| {nt:<11} | {'No Terminal':<15} |")
print("=" * 45)
for t in sorted(terminales):
    print(f"| {t:<11} | {'Terminal':<15} |")
print("=" * 45)


simbolo_inicial = list(gramatica.keys())[0]

first = calcular_first(gramatica)
follow = calcular_follow(gramatica, first, simbolo_inicial)
tabla_ll1 = construir_tabla_LL1(gramatica, first, follow)

imprimir_conjuntos(first, "first")
imprimir_conjuntos(follow, "follow")
imprimir_tabla_LL1(tabla_ll1)

mapa = asignarToken_Terminal(terminales)
print("Tokens")
for clave,valor in mapa.items():
    print(f"Terminal: {clave} -> Token: {valor}")

sigma = "(L|D)+"
cadenaSimbolica = generar_cadena_simbólica(sigma,ER)
tokens = lexemas(ER,sigma,cadenaSimbolica)