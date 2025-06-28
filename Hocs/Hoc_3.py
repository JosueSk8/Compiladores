import tkinter as tk
from tkinter import messagebox
from os import system
from Analizadores.AnalizadorLexico import generar_cadena_simbólica, lexemas
from Analizadores.AnalizadorLALR import analizar_lalr
from Analizadores.AnalizadorLL1 import construir_gramatica_desde_cadena
from Almacen.almacen import cargar_afds, cargar_gramaticas
from Utilidades.First_Follow import First
from Analizadores.AnalizadorLR1 import items_LR1
from Analizadores.AnalizadorLALR import construir_tabla_LALR1
from DescensoRecursivo.DescensoFunciones import DescensoFuncionesPostfija, evaluar_postfija, corregir_tokens

import re
variables = {}

mapa = {
    '+': 10, '-': 20, '*': 30, '/': 40, '^': 50, '(': 60, ')': 70, '=': 80,
    'num': 110, 'id': 120, 'pyc': 140, '++': 90, '--': 100, '$': 0
}
mapa_inverso = {v: k for k, v in mapa.items()}
for t in (101, 102, 103, 104, 105, 106, 107, 108, 109):
    mapa_inverso[t] = 'funcion'
mapa_inverso[120] = 'id'

def Hock_3_desde_ventana(cadena=None):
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

    print("\n🧾 Análisis de la entrada:\n")

    instrucciones = re.findall(r'[^;]+;', cadena)
    consultadas = []  # lista para guardar variables llamadas

    for linea in instrucciones:
        linea = linea.strip()
        if not linea:
            continue

        print(f"\n📥 Analizando línea: {linea}")
        simb = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simb)
        corregir_tokens(tokens)
        tokens = [tok for tok in tokens if tok.token not in (130,)]  # elimina espacios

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

        # Asignación: id = expr;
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

        # Consulta de variable: id;
        elif len(tokens) == 2 and tokens[0].token == 120 and tokens[1].token == 140:
            var = tokens[0].lexema
            consultadas.append(var)
            if var in variables:
                print(f"📌 {var} = {variables[var]}")
            else:
                print(f"⚠️ Variable '{var}' no declarada.")

        # Instrucciones sueltas como: a++;, --b;, ++a;, b--;
        elif len(tokens) == 3 and tokens[2].token == 140:
            if tokens[0].token == 120 and tokens[1].token in (90, 100):  # a ++ ;
                parser = DescensoFuncionesPostfija(tokens[:2])
                postfija = parser.analizar()
                print("📤 Postfija:", postfija)
                if postfija:
                    evaluar_postfija(postfija, variables)
                    print(f"✅ Modificada: {tokens[0].lexema}")
                else:
                    print("❌ Error en instrucción unitaria.")
            elif tokens[0].token in (90, 100) and tokens[1].token == 120:  # ++ a ;
                parser = DescensoFuncionesPostfija(tokens[:2])
                postfija = parser.analizar()
                print("📤 Postfija:", postfija)
                if postfija:
                    evaluar_postfija(postfija, variables)
                    print(f"✅ Modificada: {tokens[1].lexema}")
                else:
                    print("❌ Error en instrucción unitaria.")

        # Expresión directa (sin asignación): sin(a * b);
        else:
            parser = DescensoFuncionesPostfija(tokens)
            postfija = parser.analizar()
            print("📤 Postfija:", postfija)
            if postfija:
                resultado = evaluar_postfija(postfija, variables)
                print(f"✅ Resultado: {resultado}")
            else:
                print("❌ Error sintáctico al evaluar expresión.")

    # Mostrar solo las variables consultadas, si hay
    if consultadas:
        print("\n📦 Salida:")
        for var in consultadas:
            if var in variables:
                print(f"{var} = {variables[var]}")
            else:
                print(f"⚠️ Variable '{var}' no declarada.")
    else:
        print("\n📦 Variables actuales:")
        for k, v in variables.items():
            print(f"{k} = {v}")

    system("pause")
    system("cls")



def Hoc3():
    system("cls")
    def analizar_desde_textbox():
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una expresión.")
            return
        try:
            Hock_3_desde_ventana(cadena)
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    ventana = tk.Tk()
    ventana.title("HOC 3 - Funciones, Variables y Evaluación")
    ventana.geometry("700x500")
    ventana.configure(bg="#0d7ae1")  # Fondo azul

    try:
        ventana.iconbitmap("Utilidades/dragon.ico")  # Icono
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono: {e}")

    tk.Label(ventana, text="Ingresa expresiones o asignaciones (una por línea):",
             font=("Arial", 12), bg="#0d7ae1", fg="black").pack(pady=5)  # Texto negro

    entrada = tk.Text(ventana, height=22, width=80, font=("Courier", 11), bg="white")
    entrada.pack(padx=10, pady=10)

    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="green", fg="white", font=("Arial", 11)).pack(pady=10)  # Botón verde

    ventana.mainloop()

