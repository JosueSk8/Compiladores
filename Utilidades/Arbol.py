from graphviz import Digraph


def imprimir_arbol(arbol, nivel=0):
    """
    Imprime un árbol sintáctico de manera jerárquica.
    Cada nodo puede tener un nombre ('nodo'), valor ('valor'), y una lista de hijos ('hijos').
    """
    if arbol is None:
        print("⚠️ Árbol vacío.")
        return

    indent = "  " * nivel
    nodo = arbol.get("nodo", "?")
    valor = arbol.get("valor", None)

    if valor is not None:
        print(f"{indent}🔸 {nodo}: '{valor}'")
    else:
        print(f"{indent}📂 {nodo}")

    for hijo in arbol.get("hijos", []):
        imprimir_arbol(hijo, nivel + 1)


def graficar_arbol(arbol, nombre_archivo="arbol_sintactico"):
    """
    Genera un gráfico visual del árbol sintáctico usando Graphviz.
    """
    dot = Digraph(comment="Árbol Sintáctico")
    contador = {"id": 0}

    def agregar_nodo(nodo, padre_id=None):
        actual_id = f"n{contador['id']}"
        contador["id"] += 1

        etiqueta = nodo["nodo"]
        if "valor" in nodo:
            etiqueta += f"\n'{nodo['valor']}'"

        dot.node(actual_id, etiqueta, shape='box', style='filled', color='lightblue')

        if padre_id:
            dot.edge(padre_id, actual_id)

        for hijo in nodo.get("hijos", []):
            agregar_nodo(hijo, actual_id)

    agregar_nodo(arbol)
    dot.render(f"{nombre_archivo}", format="png", cleanup=True)
    print(f"✅ Árbol graficado como {nombre_archivo}.png")
