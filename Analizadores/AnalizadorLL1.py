
from os import system

import tkinter as tk
from tkinter import scrolledtext
import textwrap 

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
        regla = regla.strip()
        if not regla or "->" not in regla:
            continue  # saltar reglas vacías o mal formadas

        izquierda, derecha = regla.split("->", 1)
        producciones = derecha.split("|")
        izquierda = izquierda.strip()

        if izquierda not in gramatica:
            gramatica[izquierda] = []

        for produccion in producciones:
            simbolos = produccion.strip().split()
            # Reemplazar 'eps' por 'ε' internamente
            simbolos = ['ε' if simbolo == 'eps' else simbolo for simbolo in simbolos]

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
    while True:
        mapa = {}
        print("\n\n\tAsigna un token numérico a cada símbolo terminal (Enter = reiniciar, S = salir)\n")
        reiniciar = False
        salir = False

        for terminal in terminales:
            while True:
                entrada = input(f"Token para {terminal} : ").strip()

                if entrada == "":
                    print("\n🔄 Reiniciando asignación de tokens...\n")
                    reiniciar = True
                    break

                if entrada.lower() == "s":
                    print("\n🚪 Saliendo al menú principal...\n")
                    salir = True
                    break

                try:
                    token = int(entrada)
                    if token in mapa.values():
                        print("⚠️ Ese token ya fue asignado. Usa un valor diferente.")
                        continue
                    mapa[terminal] = token
                    break
                except ValueError:
                    print("❌ Entrada inválida. Por favor, ingresa un número entero.")
            
            if reiniciar or salir:
                break

        if salir:
            return None  # Sale al menú principal
        if not reiniciar:
            return mapa  # Finaliza y retorna el mapa si no hubo reinicio


def analizar_ll1(tokens, tabla_ll1, simbolo_inicial, mapa, cadena_original, tokens_lexicos):
    pila = [mapa.get("$", "$"), simbolo_inicial]
    i = 0

    # Interfaz
    ventana = tk.Tk()
    ventana.title("Análisis LL(1)")
    ventana.geometry("1500x800")
    color_fondo = "#1e1e1e"
    color_texto = "white"
    ventana.configure(bg=color_fondo)

    # Título
    tk.Label(
        ventana, text="Análisis Sintáctico LL(1)",
        font=("Arial", 16, "bold"), bg=color_fondo, fg=color_texto
    ).pack(pady=5)

    # Cabecera fija
    encabezado = tk.Text(
        ventana, height=3, font=("Consolas", 12),
        bg=color_fondo, fg=color_texto, borderwidth=0
    )
    encabezado.pack(fill="x")
    encabezado.insert(tk.END, "┌" + "─" * 37 + "┬" + "─" * 82 + "┬" + "─" * 36 + "┐\n")
    encabezado.insert(tk.END, "│ {:<35} │ {:<80} │ {:<34} │\n".format("Pila", "Entrada", "Acción"))
    encabezado.insert(tk.END, "├" + "─" * 37 + "┼" + "─" * 82 + "┼" + "─" * 36 + "┤\n")
    encabezado.config(state="disabled")

    # Consola desplazable
    consola = scrolledtext.ScrolledText(
        ventana, font=("Consolas", 12),
        bg=color_fondo, fg=color_texto,
        height=40, width=170, state='normal'
    )
    consola.pack(expand=True, fill='both')

    def log_fila(pila_str, entrada_str, accion_str):
        consola.config(state='normal')
        entrada_lineas = textwrap.wrap(entrada_str.strip(), width=80)
        if not entrada_lineas:
            entrada_lineas = [""]

        consola.insert(tk.END, f"│ {pila_str:<35} │ {entrada_lineas[0]:<80} │ {accion_str:<34} │\n")
        for linea in entrada_lineas[1:]:
            consola.insert(tk.END, f"│ {'':<35} │ {linea:<80} │ {'':<34} │\n")
        consola.insert(tk.END, "├" + "─" * 37 + "┼" + "─" * 82 + "┼" + "─" * 36 + "┤\n")
        consola.config(state='disabled')
        consola.see(tk.END)

    # Análisis LL(1)
    while pila:
        tope = pila.pop()
        actual = tokens[i] if i < len(tokens) else None
        pila_mostrar = pila.copy()
        pila_str = '$ ' + ' '.join(str(x) for x in pila_mostrar[1:]) if pila_mostrar else '$'

        # Mostrar entrada a partir del token i, usando lexemas
        entrada_str = ' '.join(token.lexema for token in tokens_lexicos[i:])

        if tope == actual:
            log_fila(pila_str, entrada_str, f"✔ Pop {str(tope)}")
            i += 1
        elif tope in tabla_ll1:
            if actual in tabla_ll1[tope]:
                produccion = tabla_ll1[tope][actual]
                if produccion != ['ε']:
                    pila.extend(reversed(produccion))
                produccion_str = ' '.join(str(x) for x in produccion)
                log_fila(pila_str, entrada_str, f"➡ {str(tope)} → {produccion_str}")
            else:
                log_fila(pila_str, entrada_str, f"❌ Sin entrada [{str(tope)}][{str(actual)}]")
                break
        else:
            log_fila(pila_str, entrada_str, f"❌ Símbolo inesperado '{str(tope)}'")
            break

    # Resultado final
    consola.config(state='normal')
    if i == len(tokens):
        consola.insert(tk.END, "\n✅ Cadena aceptada correctamente\n")
        resultado = True
    else:
        consola.insert(tk.END, "\n❌ Cadena no aceptada\n")
        resultado = False
    consola.config(state='disabled')
    consola.yview_moveto(0.0)

    ventana.mainloop()
    return resultado


#consola
"""def analizar_ll1(tokens, tabla_ll1, simbolo_inicial, mapa, cadena_original):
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
            print("{:<30} {:<50} {:<20}".format(pila_str, entrada_str, f"✔ Pop {tope}"))
            i += 1
        elif tope in tabla_ll1:
            if actual in tabla_ll1[tope]:
                produccion = tabla_ll1[tope][actual]
                if produccion != ['ε']:
                    pila.extend(reversed(produccion))
                print("{:<30} {:<50} {:<20}".format(pila_str, entrada_str, f"➡ {tope} → {' '.join(str(x) for x in produccion)}"))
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
        return False"""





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

def convertir_terminales_a_tokens_en_tabla(tabla_ll1, mapa):
    nueva_tabla = {}
    for nt, producciones in tabla_ll1.items():
        nueva_tabla[nt] = {}
        for terminal, produccion in producciones.items():
            nueva_produccion = []
            for simbolo in produccion:
                if simbolo in tabla_ll1:  # No terminal
                    nueva_produccion.append(simbolo)
                elif simbolo == 'ε':
                    nueva_produccion.append(simbolo)
                elif simbolo in mapa:
                    nueva_produccion.append(mapa[simbolo])  # terminal -> token
                else:
                    raise ValueError(f"Símbolo terminal '{simbolo}' no tiene token asignado en el mapa.")
            # Reemplazamos el terminal clave si es necesario
            terminal_key = terminal if isinstance(terminal, int) else mapa.get(terminal, terminal)
            nueva_tabla[nt][terminal_key] = nueva_produccion
    return nueva_tabla


def imprimir_conjuntos(conjuntos, nombre):
    print(f"\nConjuntos {nombre.upper()}")
    print("=" * 45)
    for simbolo, conjunto in conjuntos.items():
        conjunto_str = ", ".join(sorted(conjunto))
        print(f"{simbolo:<10} -> {conjunto_str}")
    print("=" * 45)
    print("\n")


def imprimir_tabla_LL1(tabla):
    system("color 6")
    simbolos_terminales = sorted({t for filas in tabla.values() for t in filas if t != 'ε'})
    encabezado = "| {:^10} ".format("NT") + "".join(f"| {t:^10} " for t in simbolos_terminales) + "|"
    print("\nTabla LL(1)")
    print("=" * len(encabezado))
    print(encabezado)
    print("-" * len(encabezado))
    for nt, fila in tabla.items():
        fila_str = "| {:^10} ".format(nt)
        for t in simbolos_terminales:
            produccion = fila.get(t, "")
            prod_str = " ".join(produccion) if produccion else ""
            fila_str += f"| {prod_str:^10} "
        fila_str += "|"
        print(fila_str)
    print("=" * len(encabezado))
    print("\n")
    

