from Analizadores.AnalizadorLL1 import construir_gramatica_desde_cadena
from Analizadores.AnalizadorSLR import traducir_lexemas_a_simbolos
from Almacen.almacen import cargar_gramaticas
from Analizadores.AnalizadorLexico import *
from Analizadores.AnalizadorLR1 import *
from Analizadores.AnalizadorLALR import *
from DescensoRecursivo.E_Aritmeticas import DescensoAritmeticasPostfija, convertir_postfija_simbolica_a_real, evaluar_postfija
from Utilidades.First_Follow import *

import tkinter as tk
from tkinter import messagebox
from os import system

def Hoc1():
    system("cls")
    def analizar_desde_textbox():
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una expresión.")
            return
        try:
            Hock_1_desde_ventana(cadena)
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    ventana = tk.Tk()
    ventana.title("HOC 1 - Analizador de Expresiones Aritmeticas")
    ventana.geometry("700x500")
    ventana.configure(bg="#0d7ae1")

    try:
        ventana.iconbitmap("Utilidades/dragon.ico")
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono: {e}")

    tk.Label(ventana, text="Ingresa expresiones o asignaciones (una por línea):",
             font=("Arial", 12), bg="#0d7ae1", fg="black").pack(pady=5)  # ← Color del texto cambiado a negro

    global entrada
    entrada = tk.Text(ventana, height=22, width=80, font=("Courier", 11), bg="white")
    entrada.pack(padx=10, pady=10)

    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="green", fg="white", font=("Arial", 11)).pack(pady=10)  # ← Botón verde

    ventana.mainloop()


def evaluar_entrada_hoc1(cadena, afd, clase_postfija, convertir_postfija, evaluar_postfija):

    lineas = cadena.strip().splitlines()
    resultados = []

    for linea in lineas:
        if not linea.strip():
            continue  # ignorar líneas vacías
        simbolica = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simbolica)
        #tokens = [t for t in tokens if t.token != 90]  # ← filtro de espacios
        tokens = [t for t in tokens if t.token not in (90, 80)]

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
    afds = cargar_afds("Almacen/AFD_Hocks.json")
    afd = afds[0]
    gramaticas = cargar_gramaticas("Almacen/hocks_gramaticas.json")
    gramatica = gramaticas[0]["gramatica"]

    mapa = {
        '+': 10, '-': 20, '*': 30, '/': 40,
        '(': 50, ')': 60, 'num': 70,
        ' ': 90, '$': 0
    }
    mapa_inverso = {v: k for k, v in mapa.items()}

    migramatica = construir_gramatica_desde_cadena(gramatica)
    imprimir_gramatica(migramatica)
    simbolo_inicial = list(migramatica.keys())[0]

    first = First(migramatica)
    first["$"] = {"$"}

    estados_lr1, transiciones_lr1 = items_LR1(migramatica, first, simbolo_inicial)
    estados_lalr1, lr1_a_lalr1 = construir_estados_LALR1(estados_lr1)
    estados_lalr1, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, migramatica)

    lineas = cadena.strip().splitlines()
    resultados_finales = []

    for linea in lineas:
        if not linea.strip():
            continue  # ignorar líneas vacías

        print(f"\n📥 Analizando línea: {linea}")
        simb = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simb)
        tokens = [t for t in tokens if t.token != 90]

        tokens_simbolicos = [t.token for t in tokens] + [0]
        print(f"\n\tTokens generados\n\t{tokens_simbolicos}")

        entrada_simbolos = traducir_lexemas_a_simbolos(tokens, mapa_inverso)
        analizar_lalr(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens)

        resultados = evaluar_entrada_hoc1(
            linea,
            afd=afd,
            clase_postfija=DescensoAritmeticasPostfija,
            convertir_postfija=convertir_postfija_simbolica_a_real,
            evaluar_postfija=evaluar_postfija
        )

        resultados_finales.extend(resultados)

    # Mostrar resumen final
    print("\n🧾 Resultados finales de todas las expresiones:\n")
    for r in resultados_finales:
        print(r)

    system("pause")
    system("cls")




