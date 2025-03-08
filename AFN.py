from graphviz import Digraph

class AFN:
    contador = 1
    def __init__(self, estado_inicial, estado_aceptacion, transiciones,tipo = None,operandos=None):
        self.id = f"AFN {AFN.contador}"
        AFN.contador += 1
        self.estado_inicial = estado_inicial
        self.estado_aceptacion = estado_aceptacion
        self.transiciones = transiciones
        self.alfabeto = set() # un conjunto para eliminar repiticiones y lo pasamos a lista
        self.tipo = tipo
        self.operando = operandos


        for transicion in transiciones:
            #if transicion.simbolo != 'ε':  # No incluir transiciones epsilon en el alfabeto
            self.alfabeto.add(transicion.simbolo)


    def __str__(self):
        resultado = f"AFN:\nEstado Inicial: {self.estado_inicial.nombre}\n"
        resultado += f"Estado de Aceptación: {self.estado_aceptacion.nombre}\n"
        resultado += f"Alfabeto: Σ = {self.alfabeto}\n\n"
        resultado  += f"Expresion regular : {self.expresion_regular()}\n"
        resultado += "Transiciones:\n\n" + "\n".join(str(t) for t in self.transiciones)+"\n"
        return resultado

    def getID(self):
        return self.id

    #generar la exprecion regular, segun el tipo que le damos
    def expresion_regular(self):
        """Genera la expresión regular del AFN según su tipo de operación"""
        if self.tipo == "BASICO":
            return self.operandos[0]  # El símbolo del AFN básico
        elif self.tipo == "UNION":
            return f"({self.operandos[0].expresion_regular()}|{self.operandos[1].expresion_regular()})"
        elif self.tipo == "CONCATENACION":
            return f"({self.operandos[0].expresion_regular()}{self.operandos[1].expresion_regular()})"
        elif self.tipo == "KLEENE":
            return f"({self.operandos[0].expresion_regular()})*"
        elif self.tipo == "MAS":
            return f"({self.operandos[0].expresion_regular()})+"
        elif self.tipo == "OPCIONAL":
            return f"({self.operandos[0].expresion_regular()})?"
        else:
            return "Expresión desconocida"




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