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

# Diccionario de variables
variables = {}

# Mapa de símbolos
mapa = {
    '+': 10,
    '-': 20,
    '*': 30,
    '/': 40,
    '^': 50,
    '(': 60,
    ')': 70,
    '=': 80,
    'num': 110,       # corresponde al estado con token 110 en el AFD (Dígitos)
    'id': 120,        # corresponde a L + (L|D)*, token 120   # también mapeado como id si lo reconoces por el lexema
    'pyc': 140,       # corresponde al símbolo ';' → token 140
    '++': 90,         # este NO está en tu lista original, elige un libre
    '--': 100,        # este tampoco, elige otro libre
    '$': 0            # fin de cadena
}



# Inverso para análisis sintáctico
mapa_inverso = {v: k for k, v in mapa.items()}
for t in (101, 102, 103, 104, 105, 106, 107, 108, 109):
    mapa_inverso[t] = 'funcion'

mapa_inverso[120] = 'id'

def Hock_3_desde_ventana(cadena=None):
    variables.clear()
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

    for linea in cadena.strip().splitlines():
        if not linea.strip():
            continue

        print(f"\n📥 Analizando línea: {linea}")
        simb = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simb)
        corregir_tokens(tokens)
        tokens = [tok for tok in tokens if tok.token not in (90, 100, 130)]  # Elimina ++, --, espacios

        print("\n🔎 Tokens:")
        for t in tokens:
            print(f"{t.lexema} → Token: {t.token}")

        if not tokens:
            print("❌ No se detectaron tokens.")
            continue

        # Validación con LALR
        entrada_simbolos = [t.token for t in tokens] + [0]
        entrada_simbolica = [mapa_inverso[t] for t in entrada_simbolos if t != 0]

        correcto = analizar_lalr(accion, goto, entrada_simbolica, simbolo_inicial, mapa_inverso, tokens)
        if not correcto:
            print("❌ Error sintáctico.")
            continue

        # Evaluación
        if len(tokens) >= 4 and tokens[0].token == 120 and tokens[1].token == 80:
            # Asignación: id = expr;
            var = tokens[0].lexema
            expr_tokens = tokens[2:-1]  # Excluye el pyc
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
            # Consulta: x;
            var = tokens[0].lexema
            if var in variables:
                print(f"📌 {var} = {variables[var]}")
            else:
                print(f"⚠️ Variable '{var}' no declarada.")
        else:
            # Evaluar como expresión directa
            parser = DescensoFuncionesPostfija(tokens)
            postfija = parser.analizar()
            print("📤 Postfija:", postfija)
            if postfija:
                resultado = evaluar_postfija(postfija, variables)
                print(f"✅ Resultado: {resultado}")
            else:
                print("❌ Error sintáctico al evaluar expresión.")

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

