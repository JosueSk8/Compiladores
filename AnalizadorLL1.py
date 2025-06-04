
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

def analizar_ll1(tokens, tabla_ll1, simbolo_inicial, mapa, cadena_original):
    # Agregamos '$' al final para marcar fin
    cadena_mostrar = cadena_original + '$'

    # La pila inicia con '$' en lugar de 0
    pila = [mapa.get("$", "$"), simbolo_inicial]
    i = 0

    print("{:<30} {:<50} {:<20}".format("Pila", "Entrada", "Acción"))
    print("-" * 100)

    while pila:
        tope = pila.pop()
        actual = tokens[i] if i < len(tokens) else None

        # Mostrar la pila con $ primero, luego los demás símbolos desde el fondo al tope
        pila_mostrar = pila.copy()
        pila_str = '$ ' + ' '.join(str(x) for x in pila_mostrar[1:]) if pila_mostrar else '$'

        entrada_str = cadena_mostrar[i:]

        if tope == actual:
            print("{:<30} {:<50} {:<20}".format(pila_str, entrada_str, f"✔ Match {tope}"))
            i += 1
        elif tope in tabla_ll1:
            if actual in tabla_ll1[tope]:
                produccion = tabla_ll1[tope][actual]
                if produccion != ['ε']:
                    pila.extend(reversed(produccion))
                print("{:<30} {:<50} {:<20}".format(pila_str, entrada_str, f"➡ Expandir {tope} → {' '.join(str(x) for x in produccion)}"))
            else:
                print("{:<30} {:<50} {:<20}".format(pila_str, entrada_str, f"❌ Error: no hay entrada para {tope} con {actual}"))
                return False
        else:
            print("{:<30} {:<50} {:<20}".format(pila_str, entrada_str, f"❌ Error: símbolo inesperado '{tope}'"))
            return False

    if i == len(tokens):
        print("✅ Cadena aceptada\n")
        return True
    else:
        print("❌ Error: tokens restantes sin analizar\n")
        return False





def convertir_tabla_ll1_a_tokens(tabla_ll1_original, mapa):
    tabla_convertida = {}
    for nt, reglas in tabla_ll1_original.items():
        tabla_convertida[nt] = {}
        for terminal_str, produccion in reglas.items():
            if terminal_str == 'epsilon':
                # epsilon no es terminal, se maneja en producción
                continue
            token = mapa.get(terminal_str)
            if token is not None:
                tabla_convertida[nt][token] = produccion
            else:
                print(f"Advertencia: Terminal '{terminal_str}' no tiene token asignado en el mapa.")
    return tabla_convertida




#Pruebas


#cadena = """E -> T Ep; Ep -> OR T Ep|epsilon; T -> C Tp; Tp -> conc C Tp | epsilon; C-> F Cp; Cp -> CerrPos Cp | CerrKleen Cp | Opc Cp | epsilon; F-> ParIzq E ParDer | simb;"""
cadena = """E -> T Ep; Ep -> OR T Ep|ε; T -> C Tp; Tp -> conc C Tp | ε; C-> F Cp; Cp -> CerrPos Cp | CerrKleen Cp | Opc Cp | ε; F-> ParIzq E ParDer | simb;"""

cadenaSimbolica = generar_cadena_simbólica(cadena, AFD_GRAMATICA)

print("Analizando la gramatica")
tokens = lexemas(AFD_GRAMATICA, cadena, cadenaSimbolica)
tokens_numericos = [t.token for t in tokens]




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


#mapa = asignarToken_Terminal(terminales) #Se comento para ahorrar tiempo
#mapa["$"] = 0
mapa = { #Solo para pruebas, se debe de borrar este mapa ya que la funcion de arriba asigna los tokens el usuario de forma manual
    "OR":10,
    "conc":20,
    "CerrPos":30,
    "CerrKleen":40,
    "Opc":50,
    "ParIzq":60,
    "ParDer":70,
    "simb":80,
    "$":0
}
print("Tokens")
for clave,valor in mapa.items():
    print(f"Terminal: {clave} -> Token: {valor}")


.





