from AnalizadorLL1 import construir_gramatica_desde_cadena
from AnalizadorSLR import traducir_lexemas_a_simbolos
from almacen import cargar_afds,cargar_gramaticas
from AnalizadorLexico import *
from AnalizadorLR1 import *
from AnalizadorLALR import *
from E_Aritmeticas import DescensoAritmeticasPostfija, convertir_postfija_simbolica_a_real, evaluar_postfija

import tkinter as tk
from tkinter import messagebox
from os import system

def lanzar_interfaz():
    def analizar_desde_textbox():
        # Captura el contenido del Text (con saltos de línea reales)
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una expresión.")
            return
        try:
            # Llamamos a Hock_1 con la cadena capturada
            Hock_1_desde_ventana(cadena)
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    # Ventana principal
    ventana = tk.Tk()
    ventana.title("HOC 1 - Analizador de Expresiones")
    ventana.geometry("600x480")

    # Etiqueta
    tk.Label(ventana, text="Ingresa expresiones aritméticas (una por línea):", font=("Arial", 12)).pack(pady=5)

    # Caja de texto multilínea
    entrada = tk.Text(ventana, height=20, width=70, font=("Courier", 11))
    entrada.pack(padx=10, pady=10)

    # Botón analizar
    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="#4CAF50", fg="white", font=("Arial", 11)).pack(pady=10)

    ventana.mainloop()


def evaluar_entrada_hoc1(cadena, afd, clase_postfija, convertir_postfija, evaluar_postfija):

    lineas = cadena.strip().splitlines()
    resultados = []

    for linea in lineas:
        if not linea.strip():
            continue  # ignorar líneas vacías
        simbolica = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simbolica)
        tokens = [t for t in tokens if t.token != 90]  # ← filtro de espacios

        parser = clase_postfija(tokens)
        postfija_simbolica = parser.analizar()
        if postfija_simbolica is None:
            resultados.append(f"{linea} = ❌ Error de sintaxis")
            continue

        postfija_real = convertir_postfija(postfija_simbolica, tokens)
        try:
            resultado = evaluar_postfija(postfija_real)
            resultados.append(f"{linea} = {resultado}")
        except Exception as e:
            resultados.append(f"{linea} = ❌ Error en evaluación: {e}")

    return resultados
def Hock_1_desde_ventana(cadena):
    afds = cargar_afds("AFD_Hocks.json")
    afd = afds[0]
    gramaticas = cargar_gramaticas("hocks_gramaticas.json")
    gramatica = gramaticas[1]["gramatica"]

    cadenaSimbolica = generar_cadena_simbólica(cadena, afd)
    tokens = lexemas(afd, cadena, cadenaSimbolica)
    tokens = [t for t in tokens if t.token != 90]  #  Elimina solo los espacios, conserva los saltos de línea

    tokens_simbolicos = [token.token for token in tokens]
    tokens_simbolicos.append(0)

    print("\n\tTokens generados\n\t\t")
    print(f"\n\t{tokens_simbolicos}")

    mapa = {
        '+': 10, '-': 20, '*': 30, '/': 40,
        '(': 50, ')': 60, 'num': 70,
        '\n': 80, ' ': 90, '$': 0
    }
    mapa_inverso = {v: k for k, v in mapa.items()}

    migramatica = construir_gramatica_desde_cadena(gramatica)
    imprimir_gramatica(migramatica)
    simbolo_inicial = list(migramatica.keys())[0]
    system("pause")

    first = First(migramatica)
    first["$"] = {"$"}

    estados_lr1, transiciones_lr1 = items_LR1(migramatica, first, simbolo_inicial)
    estados_lalr1, lr1_a_lalr1 = construir_estados_LALR1(estados_lr1)
    estados_lalr1, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, migramatica)

    entrada_simbolos = traducir_lexemas_a_simbolos(tokens, mapa_inverso)
    resultado = analizar_lalr(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens)
    system("pause")

    resultados = evaluar_entrada_hoc1(
        cadena,
        afd=afd,
        clase_postfija=DescensoAritmeticasPostfija,
        convertir_postfija=convertir_postfija_simbolica_a_real,
        evaluar_postfija=evaluar_postfija
    )

    print("\n\n\tResultados de las operaciones Aritméticas: \n")
    for r in resultados:
        print(r, end="\n")

    system("pause")
    system("cls")

if __name__ == "__main__":
    lanzar_interfaz()


"""def Hock_1():
    afds = cargar_afds("AFD_Hocks.json")
    afd = afds[0]  # Afd de expresiones aritmeticas
    gramaticas = cargar_gramaticas("hocks_gramaticas.json")
    gramatica = gramaticas[1]
    gramatica = gramatica["gramatica"]

    cadena = input("Digite expresiones aritmeticas: ")
    cadenaSimbolica = generar_cadena_simbólica(cadena, afd)
    tokens = lexemas(afd, cadena, cadenaSimbolica)
    tokens = [t for t in tokens if t.token != 90]  # ← agrega esto

    tokens_simbolicos = [token.token for token in tokens]
    tokens = [t for t in tokens if t.token != 90]  # ← elimina espacios
    system("pause")

    tokens_simbolicos.append(0)
    print("\n\tTokens generdos\n\t\t")
    print(f"\n\t{tokens_simbolicos}")  # Arreglo de tokens [10,20,40,40,40... ]

    mapa = {
        '+': 10,
        '-': 20,
        '*': 30,
        '/': 40,
        '(': 50,
        ')': 60,
        'num': 70,
        '\\n': 80,
        ' ': 90,
        '$': 0
    }
    mapa_inverso = {v: k for k, v in mapa.items()}

    migramatica = construir_gramatica_desde_cadena(gramatica)
    imprimir_gramatica(migramatica)
    simbolo_inicial = list(migramatica.keys())[0]
    system("pause")

    first = First(migramatica)
    first["$"] = {"$"}

    estados_lr1, transiciones_lr1 = items_LR1(migramatica, first, simbolo_inicial)
    estados_lalr1, lr1_a_lalr1 = construir_estados_LALR1(estados_lr1)
    estados_lalr1, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, migramatica)

    entrada_simbolos = traducir_lexemas_a_simbolos(tokens, mapa_inverso)
    resultado = analizar_lalr(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens)
    system("pause")

    resultados = evaluar_entrada_hoc1(
        cadena,
        afd=afd,
        clase_postfija=DescensoAritmeticasPostfija,
        convertir_postfija=convertir_postfija_simbolica_a_real,
        evaluar_postfija=evaluar_postfija
    )

    print("\n\n\tResultados de las operaciones Artimeticas: \n")
    for r in resultados:
        print(r,end="\n")

    system("pause")
    system("cls")"""

