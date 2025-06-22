import tkinter as tk
from tkinter import messagebox
from os import system

from Analizadores.AnalizadorLexico import generar_cadena_simbólica, lexemas
from Analizadores.AnalizadorLALR import analizar_lalr, analizar_lalrHoc5
from Almacen.almacen import cargar_afds, cargar_gramaticas
from Utilidades.First_Follow import First
from Analizadores.AnalizadorLR1 import items_LR1
from Analizadores.AnalizadorLALR import construir_tabla_LALR1
from DescensoRecursivo.EvaladorHoc5 import EvaluadorHoc5
from Analizadores.AnalizadorLL1 import construir_gramatica_desde_cadena
from Utilidades.Arbol import  imprimir_arbol,graficar_arbol
from DescensoRecursivo.EvaladorHoc5 import corregir_tokens_hoc5
from DescensoRecursivo.GeneradorInstruccionesHoc5 import  GeneradorInstruccionesHoc5
from DescensoRecursivo.EjecutorHoc5 import ejecutar_instrucciones
from Utilidades.utilidades import imprimir_gramatica

# Mapa de símbolos del AFD → terminales esperados por la gramática
mapa_inverso = {
    10: '+',
    20: '-',
    30: '*',
    40: '/',
    50: '^',
    60: '<',
    70: '>',
    80: '<=',
    90: '>=',
    100: '==',
    110: '!=',
    120: '&&',
    130: '!!',
    140: '!',
    150: '=',
    160: '(',
    170: ')',
    180: '{',
    190: '}',  #ver token
    200: 'pyc',
    210: 'num',
    220: 'id',
    230: 'espacio',      # S
    240: 'tabulacion',   # T
    250: 'ε',            # vacío

    # Palabras reservadas
    300: 'if',
    301: 'else',
    302: 'while',
    303: 'print',
    304: 'for',

    0: '$'               # Fin de cadena
}


palabras_reservadas = {
    "if": 300,
    "else": 301,
    "while": 302,
    "print": 303,
    "for": 304,              #
    "sin": 109, "cos": 101, "tan": 102,
    "log": 104, "sqrt": 106
}





def Hock_5_desde_ventana(cadena=None):
    afds = cargar_afds("Almacen/AFD_Hocks.json")
    afd = afds[3]

    gramaticas = cargar_gramaticas("Almacen/hocks_gramaticas.json")
    gramatica = gramaticas[3]["gramatica"]
    simbolo_inicial = 'Ep'
    gramatica = construir_gramatica_desde_cadena(gramatica)
    first = First(gramatica)
    first['$'] = {'$'}
    estados_lr1, transiciones_lr1 = items_LR1(gramatica, first, simbolo_inicial)
    _, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, gramatica)
    imprimir_gramatica(gramatica)

    print("\n🧾 Análisis de la entrada:\n")

    linea = cadena.strip()
    simb = generar_cadena_simbólica(linea, afd)
    tokens = lexemas(afd, linea, simb)
    corregir_tokens_hoc5(tokens, palabras_reservadas)

    print("\n🔎 Tokens:")
    for t in tokens:
        print(f"{t.lexema} → Token: {t.token}")

    # Aquí construyes la lista sincronizada
    entrada_con_lexema = []
    for t in tokens:
        simbolo = mapa_inverso.get(t.token, t.lexema)
        if simbolo != 'espacio':
            entrada_con_lexema.append((simbolo, t.lexema))

    # Ahora llamas al parser con la nueva estructura
    correcto, arbol = analizar_lalrHoc5(accion, goto, entrada_con_lexema, simbolo_inicial)
    if not correcto:
        print("❌ Error sintáctico.")
        return



    generador = GeneradorInstruccionesHoc5(entrada_con_lexema)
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

    print("📜 Instrucciones intermedias:")
    print("\n".join(instrucciones))
    print("\n💻 Ejecutando...")
    salida = ejecutar_instrucciones(instrucciones)

    print("\n📤 Salida Final:")
    for linea in salida:
        print("🖨️", linea)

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
