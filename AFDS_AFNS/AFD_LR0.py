from graphviz import Digraph
from Analizadores.AnalizadorSLR import closure,ir_a
from collections import deque


class AFD_LR0:
    def __init__(self):
        self.estados = []  # Lista de conjuntos de items LR(0)
        self.transiciones = {}  # (id_estado_actual, simbolo) -> id_estado_siguiente

    def agregar_estado(self, conjunto_items):
        if conjunto_items not in self.estados:
            self.estados.append(conjunto_items)
            return len(self.estados) - 1
        return self.estados.index(conjunto_items)

    def agregar_transicion(self, origen, simbolo, destino):
        self.transiciones[(origen, simbolo)] = destino

    def mostrar_diagrama(self, nombre_archivo="afd_lr0"):
        dot = Digraph(comment="Autómata LR(0)", format="pdf")
        dot.attr(rankdir="LR")

        dot.node("start", label="", shape="none")
        dot.edge("start", "0")
        # Agregar nodos con items como etiquetas
        for i, estado in enumerate(self.estados):
            etiqueta = f"I{i}\n"
            for A, alfa, beta in estado:
                produccion = " ".join(alfa + ["•"] + beta)
                etiqueta += f"{A} → {produccion}\n"
            dot.node(str(i), label=etiqueta, shape="circle")

        # Agregar transiciones
        for (origen, simbolo), destino in self.transiciones.items():
            dot.edge(str(origen), str(destino), label=simbolo)

        # Guardar y mostrar
        dot.render(nombre_archivo, view=True)


def construir_afd_lr0(gramatica):

    afd = AFD_LR0()
    
    # Estado inicial (closure del item inicial aumentado)
    estado_inicial = closure([('Ep', [], ['E'])], gramatica)
    id_inicial = afd.agregar_estado(estado_inicial)

    cola = deque()
    cola.append(id_inicial)

    while cola:
        estado_actual_id = cola.popleft()
        estado_actual = afd.estados[estado_actual_id]

        simbolos_vistos = set()

        for (A, alfa, beta) in estado_actual:
            if beta:
                simbolo = beta[0]
                if simbolo not in simbolos_vistos:
                    simbolos_vistos.add(simbolo)
                    nuevo_estado = ir_a(estado_actual, simbolo, gramatica)
                    if nuevo_estado:
                        nuevo_id = afd.agregar_estado(nuevo_estado)
                        afd.agregar_transicion(estado_actual_id, simbolo, nuevo_id)
                        if nuevo_id == len(afd.estados) - 1:  # nuevo estado agregado
                            cola.append(nuevo_id)

    return afd