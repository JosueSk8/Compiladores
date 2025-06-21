import tkinter as tk
from tkinter import messagebox

from Analizadores.AnalizadorLL1 import construir_gramatica_desde_cadena
from Analizadores.AnalizadorSLR import traducir_lexemas_a_simbolos
from Almacen.almacen import cargar_gramaticas
from Analizadores.AnalizadorLexico import *
from Analizadores.AnalizadorLR1 import *
from Analizadores.AnalizadorLALR import *
from Utilidades.First_Follow import *

variables = {}

def Hoc2():
    system("cls")
    def analizar_desde_textbox():
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una instrucción.")
            return
        try:
            Hock_2_desde_ventana(cadena)
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    ventana = tk.Tk()
    ventana.title("HOC 2 - Asignaciones y Expresiones")
    ventana.geometry("600x480")
    ventana.configure(bg="#0d7ae1")  # Fondo azul

    try:
        ventana.iconbitmap("Utilidades/dragon.ico")  # Icono
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono: {e}")

    tk.Label(ventana, text="Ingresa instrucciones (una por línea):",
             font=("Arial", 12), bg="#0d7ae1", fg="black").pack(pady=5)  # Texto negro

    entrada = tk.Text(ventana, height=20, width=70, font=("Courier", 11), bg="white")
    entrada.pack(padx=10, pady=10)

    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="green", fg="white", font=("Arial", 11)).pack(pady=10)  # Botón verde

    ventana.mainloop()



def evaluar_expresion_como_texto(tokens, variables):
    expresion = []
    for t in tokens:
        if t.token == 110:  # id
            if t.lexema not in variables:
                raise Exception(f"Variable '{t.lexema}' no definida")
            expresion.append(str(variables[t.lexema]))
        elif t.token == 70:  # num
            expresion.append(t.lexema)
        elif t.token in (10, 20, 30, 40):  # operadores
            expresion.append(t.lexema)
        elif t.lexema in ('(', ')'):
            expresion.append(t.lexema)
    return eval("".join(expresion))


def Hock_2_desde_ventana(cadena):
    variables.clear()
    afds = cargar_afds("Almacen/AFD_Hocks.json")
    afd = afds[1]

    gramaticas = cargar_gramaticas("Almacen/hocks_gramaticas.json")
    gramatica = gramaticas[1]["gramatica"]

    mapa = {
        '=': 5, '+': 10, '-': 20, '*': 30, '/': 40,
        '(': 50, ')': 60, 'num': 70, 'id': 110,
        ' ': 90, '$': 0
    }
    mapa_inverso = {v: k for k, v in mapa.items()}

    migramatica = construir_gramatica_desde_cadena(gramatica)
    simbolo_inicial = list(migramatica.keys())[0]

    first = First(migramatica)
    first["$"] = {"$"}

    estados_lr1, transiciones_lr1 = items_LR1(migramatica, first, simbolo_inicial)
    estados_lalr1, lr1_a_lalr1 = construir_estados_LALR1(estados_lr1)
    estados_lalr1, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, migramatica)

    lineas = cadena.strip().splitlines()
    resultados = []

    for linea in lineas:
        if not linea.strip():
            continue

        print(f"\n📥 Analizando línea: {linea}")
        simb = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simb)
        tokens = [t for t in tokens if t.token != 90]

        tokens_simbolicos = [t.token for t in tokens] + [0]
        entrada_simbolos = traducir_lexemas_a_simbolos(tokens, mapa_inverso)

        exito = analizar_lalr(accion, goto, entrada_simbolos, simbolo_inicial, mapa_inverso, tokens)
        if not exito:
            resultados.append(f"{linea} = ❌ Error de sintaxis")
            continue

        try:
            if len(tokens) >= 3 and tokens[1].lexema == "=":
                nombre_var = tokens[0].lexema
                expresion_tokens = tokens[2:]
                valor = evaluar_expresion_como_texto(expresion_tokens, variables)
                variables[nombre_var] = valor
                resultados.append(f"{linea} = ✅ {nombre_var} ← {valor}")
            else:
                valor = evaluar_expresion_como_texto(tokens, variables)
                resultados.append(f"{linea} = {valor}")
        except Exception as e:
            resultados.append(f"{linea} = ❌ Error en evaluación: {e}")

    print("\n🧾 Resultados finales:\n")
    for r in resultados:
        print(r)

    print("\n📦 Variables actuales:")
    for k, v in variables.items():
        print(f"  {k} = {v}")

    system("pause")
    system("cls")


