from graphviz import Digraph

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

    def mostrar_diagrama(self, nombre_archivo="afd_lr1", formato="pdf"):
        dot = Digraph(comment="Autómata LR(1)", format=formato)
        dot.attr(rankdir="LR")

        dot.node("start", label="", shape="none")
        dot.edge("start", "0")

        for i, estado in enumerate(self.estados):
            etiqueta = f"I{i}\n"
            for A, alfa, beta, a in estado:
                # ✅ Solución del error: convertir "•" en tupla
                produccion = " ".join(alfa + ("•",) + beta)
                etiqueta += f"{A} → {produccion}, {a}\n"
            dot.node(str(i), label=etiqueta.strip(), shape="circle")

        for (origen, simbolo), destino in self.transiciones.items():
            dot.edge(str(origen), str(destino), label=simbolo)

        salida = dot.render(nombre_archivo, view=True)
        print(f"✅ Diagrama generado: {salida}")



def construir_afd_lr1(estados, transiciones):
    afd = AFD_LR1()

    # Mapeo de conjuntos a índices
    estado_a_id = {}

    for i, estado in enumerate(estados):
        estado_lr1 = set()
        for item in estado:
            # Convertimos las listas en tuplas para que sean hashables
            cabeza = item.cabeza
            alfa = tuple(item.antes_punto)
            beta = tuple(item.despues_punto)
            lookahead = item.lookahead
            estado_lr1.add((cabeza, alfa, beta, lookahead))
        estado_id = afd.agregar_estado(estado_lr1)
        estado_a_id[frozenset(estado)] = estado_id

    for (conjunto, simbolo), destino in transiciones.items():
        origen_id = estado_a_id[frozenset(conjunto)]
        destino_id = estado_a_id[frozenset(destino)]
        afd.agregar_transicion(origen_id, simbolo, destino_id)

    return afd
