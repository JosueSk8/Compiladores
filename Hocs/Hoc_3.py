import tkinter as tk
from tkinter import messagebox
from os import system
import re

from Analizadores.AnalizadorLexico import generar_cadena_simbólica, lexemas
from Analizadores.AnalizadorLALR import analizar_lalr
from Analizadores.AnalizadorLL1 import construir_gramatica_desde_cadena
from Almacen.almacen import cargar_afds, cargar_gramaticas
from Utilidades.First_Follow import First
from Analizadores.AnalizadorLR1 import items_LR1
from Analizadores.AnalizadorLALR import construir_tabla_LALR1
from DescensoRecursivo.DescensoFunciones import DescensoFuncionesPostfija, evaluar_postfija, corregir_tokens

variables = {}

mapa = {
    '+': 10, '-': 20, '*': 30, '/': 40, '^': 50, '(': 60, ')': 70, '=': 80,
    'num': 110, 'id': 120, 'pyc': 140, '++': 90, '--': 100, '$': 0
}
mapa_inverso = {v: k for k, v in mapa.items()}
for t in range(101, 110):
    mapa_inverso[t] = 'funcion'
mapa_inverso[120] = 'id'

def Hock_3_desde_ventana(cadena=None, salida_text=None):
    afds = cargar_afds("Almacen/AFD_Hocks.json")
    afd = afds[2]  # HOC 3
    gramaticas = cargar_gramaticas("Almacen/hocks_gramaticas.json")
    gramatica = gramaticas[2]["gramatica"]
    migramatica = construir_gramatica_desde_cadena(gramatica)

    simbolo_inicial = list(migramatica.keys())[0]
    first = First(migramatica)
    first['$'] = {'$'}
    estados_lr1, transiciones_lr1 = items_LR1(migramatica, first, simbolo_inicial)
    _, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, migramatica)

    print("\n📟 Análisis de la entrada:\n")
    instrucciones = re.findall(r'[^;]+;', cadena)
    consultadas = []

    for linea in instrucciones:
        linea = linea.strip()
        if not linea:
            continue

        print(f"\n📥 Analizando línea: {linea}")
        simb = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simb)
        corregir_tokens(tokens)
        tokens = [tok for tok in tokens if tok.token not in (130,)]

        print("\n🔎 Tokens:")
        for t in tokens:
            print(f"{t.lexema} → Token: {t.token}")

        if not tokens:
            print("❌ No se detectaron tokens.")
            continue

        entrada_simbolos = [t.token for t in tokens] + [0]
        entrada_simbolica = [mapa_inverso[t] for t in entrada_simbolos if t != 0]

        correcto = analizar_lalr(accion, goto, entrada_simbolica, simbolo_inicial, mapa_inverso, tokens)
        if not correcto:
            print("❌ Error sintáctico.")
            continue

        if len(tokens) >= 4 and tokens[0].token == 120 and tokens[1].token == 80:
            var = tokens[0].lexema
            expr_tokens = tokens[2:-1]
            parser = DescensoFuncionesPostfija(expr_tokens)
            postfija = parser.analizar()
            print("📤 Postfija:", postfija)
            if postfija:
                resultado = evaluar_postfija(postfija, variables)
                variables[var] = resultado
                print(f"✅ {var} = {resultado}")
            else:
                print("❌ Error sintáctico en la expresión.")

        elif len(tokens) == 2 and tokens[0].token == 120 and tokens[1].token == 140:
            var = tokens[0].lexema
            consultadas.append(var)
            if var in variables:
                print(f"📌 {var} = {variables[var]}")
            else:
                print(f"⚠️ Variable '{var}' no declarada.")

        elif len(tokens) == 3 and tokens[2].token == 140:
            if tokens[0].token == 120 and tokens[1].token in (90, 100):
                parser = DescensoFuncionesPostfija(tokens[:2])
                postfija = parser.analizar()
                print("📤 Postfija:", postfija)
                if postfija:
                    evaluar_postfija(postfija, variables)
                    print(f"✅ Modificada: {tokens[0].lexema}")
                else:
                    print("❌ Error en instrucción unitaria.")
            elif tokens[0].token in (90, 100) and tokens[1].token == 120:
                parser = DescensoFuncionesPostfija(tokens[:2])
                postfija = parser.analizar()
                print("📤 Postfija:", postfija)
                if postfija:
                    evaluar_postfija(postfija, variables)
                    print(f"✅ Modificada: {tokens[1].lexema}")
                else:
                    print("❌ Error en instrucción unitaria.")

        else:
            parser = DescensoFuncionesPostfija(tokens)
            postfija = parser.analizar()
            print("📤 Postfija:", postfija)
            if postfija:
                resultado = evaluar_postfija(postfija, variables)
                print(f"✅ Resultado: {resultado}")
            else:
                print("❌ Error sintáctico al evaluar expresión.")

    if salida_text:
        salida_text.configure(state='normal')
        salida_text.delete("1.0", tk.END)
        salida = ""
        if consultadas:

            for var in consultadas:
                if var in variables:
                    salida += f"{var} = {variables[var]}\n"
                else:
                    salida += f"⚠️ Variable '{var}' no declarada.\n"
        salida_text.insert(tk.END, salida.strip())
        salida_text.configure(state='disabled')

def Hoc3():
    def analizar_desde_textbox():
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una expresión.")
            return
        try:
            Hock_3_desde_ventana(cadena, salida_text=salida)
        except Exception as e:
            salida.configure(state='normal')
            salida.delete("1.0", tk.END)
            salida.insert(tk.END, f"❌ Error: {e}")
            salida.configure(state='disabled')

    ventana = tk.Tk()
    ventana.title("HOC 3 - Funciones, Variables y Evaluación")
    ventana.geometry("800x600")
    ventana.configure(bg="#0d7ae1")

    try:
        ventana.iconbitmap("Utilidades/dragon.ico")
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono: {e}")

    tk.Label(ventana, text="Ingresa expresiones o asignaciones (una por línea):",
             font=("Arial", 12), bg="#0d7ae1", fg="black").pack(pady=5)

    entrada = tk.Text(ventana, height=15, width=90, font=("Courier", 11), bg="white")
    entrada.pack(padx=10, pady=10)

    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="green", fg="white", font=("Arial", 11)).pack(pady=10)

    salida = tk.Text(ventana, height=12, width=90, font=("Courier", 11), bg="white", fg="black")
    salida.configure(state='disabled')
    salida.pack(padx=10, pady=5)

    ventana.mainloop()
