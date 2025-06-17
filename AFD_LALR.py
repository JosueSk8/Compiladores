from graphviz import Digraph

class AFD_LR1:
    def __init__(self):
        self.estados = []  # Lista de conjuntos de items LR(1): (A, alfa, beta, a)
        self.transiciones = {}  # (estado_id, simbolo) → estado_id

    def agregar_estado(self, conjunto_items):
        if conjunto_items not in self.estados:
            self.estados.append(conjunto_items)
            return len(self.estados) - 1
        return self.estados.index(conjunto_items)

    def agregar_transicion(self, origen, simbolo, destino):
        self.transiciones[(origen, simbolo)] = destino

    def mostrar_diagrama(self, nombre_archivo="afd_lalr1", formato="pdf"):
        dot = Digraph(comment="Autómata LALR(1)", format=formato)
        dot.attr(rankdir="LR")

        dot.node("start", label="", shape="none")
        dot.edge("start", "0")

        for i, estado in enumerate(self.estados):
            etiqueta = f"I{i}\n"
            for A, alfa, beta, a in estado:
                produccion = " ".join(alfa + ("\u2022",) + beta)
                etiqueta += f"{A} → {produccion}, {a}\n"
            dot.node(str(i), label=etiqueta.strip(), shape="circle")

        for (origen, simbolo), destino in self.transiciones.items():
            dot.edge(str(origen), str(destino), label=simbolo)

        salida = dot.render(nombre_archivo, view=True)
        print(f"\n✅ Diagrama LALR(1) generado: {salida}")


def construir_afd_lalr1(estados_lalr1, transiciones_lr1, lr1_a_lalr1):
    afd = AFD_LR1()
    conjunto_a_idx = {}

    for idx, estado in enumerate(estados_lalr1):
        conjunto_items = set()
        for item in estado:
            conjunto_items.add((item.cabeza, tuple(item.antes_punto), tuple(item.despues_punto), item.lookahead))
        id_estado = afd.agregar_estado(conjunto_items)
        conjunto_a_idx[idx] = id_estado

    for (lr1_origen, simbolo), lr1_destino in transiciones_lr1.items():
        origen_idx = lr1_a_lalr1[estados_lalr1.index(lr1_origen)]
        destino_idx = lr1_a_lalr1[estados_lalr1.index(lr1_destino)]
        afd.agregar_transicion(origen_idx, simbolo, destino_idx)

    return afd