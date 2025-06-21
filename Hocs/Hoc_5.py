import tkinter as tk
from tkinter import messagebox
from os import system

from Analizadores.AnalizadorLexico import generar_cadena_simbólica, lexemas
from Analizadores.AnalizadorLALR import analizar_lalr
from Almacen.almacen import cargar_afds, cargar_gramaticas
from Utilidades.First_Follow import First
from Analizadores.AnalizadorLR1 import items_LR1
from Analizadores.AnalizadorLALR import construir_tabla_LALR1
from DescensoRecursivo.GeneradorInstruccionesHoc5 import GeneradorInstruccionesHoc5
from DescensoRecursivo.EvaladorHoc5 import EvaluadorHoc5
from Analizadores.AnalizadorLL1 import construir_gramatica_desde_cadena
from Utilidades.Arbol import  imprimir_arbol,graficar_arbol


# Mapa de símbolos del AFD → terminales esperados por la gramática
mapa_inverso = {
    10: '+', 20: '-', 30: '*', 40: '/', 50: '^',
    60: '<', 70: '>', 80: 'num', 90: 'pyc', 100: '=',
    110: '&&', 120: '!!', 130: '!', 140: '=', 150: '(',
    160: ')', 170: '{', 180: '}', 190: 'num', 200: 'espacio',
    210: 'inicio', 220: 'id', 230: 'pyc',
    0: '$'
}

palabras_reservadas = {
    "if": "if", "else": "else", "while": "while", "print": "print",
    "sin": "funcion", "cos": "funcion", "tan": "funcion",
    "log": "funcion", "sqrt": "funcion"
}

def corregir_tokens(tokens):
    for t in tokens:
        if t.token == 220 and t.lexema in palabras_reservadas:
            t.token = palabras_reservadas[t.lexema]

def Hock_5_desde_ventana(cadena=None):
    afds = cargar_afds("Almacen/AFD_Hocks.json")
    afd = afds[-1]

    gramaticas = cargar_gramaticas("Almacen/hocks_gramaticas.json")
    gramatica = gramaticas[-1]["gramatica"]
    simbolo_inicial = 'Ep'
    gramatica = construir_gramatica_desde_cadena(gramatica)
    first = First(gramatica)
    first['$'] = {'$'}
    estados_lr1, transiciones_lr1 = items_LR1(gramatica, first, simbolo_inicial)
    _, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, gramatica)

    print("\n🧾 Análisis de la entrada:\n")

    linea = cadena.strip()
    simb = generar_cadena_simbólica(linea, afd)
    tokens = lexemas(afd, linea, simb)
    corregir_tokens(tokens)

    print("\n🔎 Tokens:")
    for t in tokens:
        print(f"{t.lexema} → Token: {t.token}")

    entrada_simbolos = []
    tokens_filtrados = []
    for t in tokens:
        if isinstance(t.token, int):
            simbolo = mapa_inverso.get(t.token, t.lexema)
        else:
            simbolo = t.token

        if simbolo != 'espacio':
            entrada_simbolos.append(simbolo)
            tokens_filtrados.append((simbolo, t.lexema))

    entrada_simbolos.append('$')

    correcto ,arbol= analizar_lalr(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens)
    if not correcto:
        print("❌ Error sintáctico.")
        return

    generador = GeneradorInstruccionesHoc5(tokens_filtrados)
    instrucciones = generador.analizar(arbol)

    print("\n🌳 Árbol Sintáctico Generado:")
    imprimir_arbol(arbol)
    graficar_arbol(arbol, "salida/arbol_hoc5")

    print("\n📤 Instrucciones generadas:")
    for inst in instrucciones:
        print(inst)

    print("\n🚀 Resultado:")
    evaluador = EvaluadorHoc5(instrucciones)
    evaluador.ejecutar()
    evaluador.mostrar_variables()

    system("pause")
    system("cls")

def Hoc5():
    system("cls")
    def analizar_desde_textbox():
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una expresión.")
            return
        try:
            Hock_5_desde_ventana(cadena)
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    ventana = tk.Tk()
    ventana.title("HOC 5 - Control de Flujo")
    ventana.geometry("700x500")
    ventana.configure(bg="#0d7ae1")

    try:
        ventana.iconbitmap("Utilidades/dragon.ico")
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono: {e}")

    tk.Label(ventana, text="Ingresa el código (una sentencia por línea):",
             font=("Arial", 12), bg="#0d7ae1", fg="black").pack(pady=5)

    entrada = tk.Text(ventana, height=22, width=80, font=("Courier", 11), bg="white")
    entrada.pack(padx=10, pady=10)

    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="green", fg="white", font=("Arial", 11)).pack(pady=10)

    ventana.mainloop()
