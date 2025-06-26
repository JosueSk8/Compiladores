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
from DescensoRecursivo.GeneradorInstruccionesPostfija import GeneradorInstruccionesPostfija
from .hoc4_maquina_pila import ejecutar, variables as pila_vars, pila
from DescensoRecursivo.DescensoFunciones import corregir_tokens

# Mapa de símbolos
mapa = {
    '+': 10, '-': 20, '*': 30, '/': 40, '^': 50,
    '(': 60, ')': 70, 'num': 80, '=': 100, 'id': 110,
    'funcion': 109, '$': 0
}

mapa_inverso = {v: k for k, v in mapa.items()}
for t in (101, 102, 103, 104, 105, 106, 107, 108, 109):
    mapa_inverso[t] = 'funcion'

def Hock_4_desde_ventana(cadena=None):
    pila.clear()
    pila_vars.clear()

    afds = cargar_afds("Almacen/AFD_Hocks.json")
    afd = afds[2]  # HOC 3 (compatible con HOC 4)
    gramaticas = cargar_gramaticas("Almacen/hocks_gramaticas.json")
    gramatica = gramaticas[2]["gramatica"]
    migramatica = construir_gramatica_desde_cadena(gramatica)

    simbolo_inicial = list(migramatica.keys())[0]
    first = First(migramatica)
    first['$'] = {'$'}
    estados_lr1, transiciones_lr1 = items_LR1(migramatica, first, simbolo_inicial)
    _, accion, goto = construir_tabla_LALR1(estados_lr1, transiciones_lr1, migramatica)

    print("\n\tGramatica: \n\t{}".format(gramatica))

    print("\n🧾 Análisis de la entrada:\n")

    for linea in cadena.strip().splitlines():
        if not linea.strip():
            continue

        print(f"\n📥 Analizando línea: {linea}")
        simb = generar_cadena_simbólica(linea, afd)
        tokens = lexemas(afd, linea, simb)
        corregir_tokens(tokens)
        tokens = [tok for tok in tokens if tok.token not in (100, 90)]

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

        # Generar código para la pila
        if len(tokens) >= 3 and tokens[0].token == 110 and tokens[1].token == 110:
            var = tokens[0].lexema
            expr_tokens = tokens[2:]
            generador = GeneradorInstruccionesPostfija(expr_tokens)
            codigo = generador.analizar()
            if codigo:
                codigo += [('varpush', var), ('assign',), ('pop',), ('stop',)]
                print("📤 Código generado:")
                for inst in codigo:
                    print(inst)
                ejecutar(codigo)
                print(f"✅ {var} = {pila_vars.get(var)}")
            else:
                print("❌ Error al generar instrucciones.")
        else:
            generador = GeneradorInstruccionesPostfija(tokens)
            codigo = generador.analizar()
            if codigo:
                codigo += [('stop',)]
                print("📤 Código generado:")
                for inst in codigo:
                    print(inst)
                ejecutar(codigo)
                if pila:
                    print(f"✅ Resultado: {pila[-1]}")
            else:
                print("❌ Error al analizar la expresión.")

    print("\n📦 Variables actuales:")
    for k, v in pila_vars.items():
        print(f"{k} = {v}")

    system("pause")
    system("cls")

def Hoc4():
    system("cls")
    def analizar_desde_textbox():
        cadena = entrada.get("1.0", tk.END).strip()
        if not cadena:
            messagebox.showwarning("Aviso", "Por favor escribe al menos una expresión.")
            return
        try:
            Hock_4_desde_ventana(cadena)
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    ventana = tk.Tk()
    ventana.title("HOC 4 - Máquina de Pila")
    ventana.geometry("700x500")
    ventana.configure(bg="#0d7ae1")

    try:
        ventana.iconbitmap("Utilidades/dragon.ico")
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono: {e}")

    tk.Label(ventana, text="Ingresa expresiones o asignaciones (una por línea):",
             font=("Arial", 12), bg="#0d7ae1", fg="black").pack(pady=5)

    entrada = tk.Text(ventana, height=22, width=80, font=("Courier", 11), bg="white")
    entrada.pack(padx=10, pady=10)

    tk.Button(ventana, text="Analizar", command=analizar_desde_textbox,
              bg="green", fg="white", font=("Arial", 11)).pack(pady=10)

    ventana.mainloop()
