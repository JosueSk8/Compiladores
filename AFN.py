from graphviz import Digraph

class AFN:
    contador = 1
    def __init__(self, estado_inicial, estado_aceptacion, transiciones):
        self.id = f"AFN {AFN.contador}"
        AFN.contador += 1
        self.estado_inicial = estado_inicial
        self.estado_aceptacion = estado_aceptacion
        self.transiciones = transiciones
        self.alfabeto = set() # un conjunto para eliminar repiticiones y lo pasamos a lista
        self.exprecion_regular = ""

        for transicion in transiciones:
            #if transicion.simbolo != 'ε':  # No incluir transiciones epsilon en el alfabeto
            self.alfabeto.add(transicion.simbolo)


    def __str__(self):
        resultado = f"AFN:\nEstado Inicial: {self.estado_inicial.nombre}\n"
        resultado += f"Estado de Aceptación: {self.estado_aceptacion.nombre}\n"
        resultado += f"Alfabeto: Σ = {self.alfabeto}\n\n"
        resultado  += f"Expresion regular : {self.exprecion_regular}\n"
        resultado += "Transiciones:\n\n" + "\n".join(str(t) for t in self.transiciones)+"\n"
        return resultado

    def getID(self):
        return self.id

    def generar_diagrama(self, filename="afn"):
        dot = Digraph(format="pdf")
        dot.attr(rankdir="LR")  # Cambiar la orientación a horizontal

        # Estado inicial fantasma
        dot.node("", shape="point")
        dot.node(self.estado_inicial.nombre, shape="circle")

        # Agregar estados y transiciones
        for t in self.transiciones:
            dot.node(t.origen.nombre, shape="doublecircle" if t.origen.es_aceptacion else "circle")
            dot.node(t.destino.nombre, shape="doublecircle" if t.destino.es_aceptacion else "circle")
            dot.edge(t.origen.nombre, t.destino.nombre, label=t.simbolo)
        # Agregar transición desde el estado inicial fantasma
        dot.edge("", self.estado_inicial.nombre)

        # Generar el diagrama
        dot.render(filename, view=True)