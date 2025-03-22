from graphviz import Digraph

class AFN:
    contador = 1

    def __init__(self, estado_inicial, estado_aceptacion, transiciones,tipo = None,operandos=None):
        self.id = f"AFN {AFN.contador}"
        AFN.contador += 1

        self.estado_inicial = estado_inicial
        self.estado_aceptacion = estado_aceptacion
        self.transiciones = transiciones
        self.alfabeto = set() # un conjunto para eliminar repiticiones
        self.tipo = tipo
        self.operando = operandos
        #Guardamos los estados del afn en una lista
        self.estados =  set() #conjunto de estados

        self.estados.add(estado_inicial)
        self.estados.add(estado_aceptacion)



        for transicion in transiciones:
            #if transicion.simbolo != 'ε':  # No incluir transiciones epsilon en el alfabeto
            self.alfabeto.add(transicion.simbolo)
            self.estados.add(transicion.origen)
            self.estados.add(transicion.destino)

        self.estados = list(self.estados) #convertir el conjunto a una lista

        

    """def __str__(self):
        resultado = f"AFN:\nEstado Inicial: {self.estado_inicial.nombre}\n"
        resultado += f"Estado de Aceptación: {self.estado_aceptacion.nombre}\n"
        resultado += f"Alfabeto: Σ = {self.alfabeto}\n\n"
        resultado  += f"Expresion regular : {self.expresion_regular()}\n"
        resultado += "Transiciones:\n\n" + "\n".join(str(t) for t in self.transiciones)+"\n"
        return resultado"""
    
    """def __str__(self):
        resultado = "Estados: "
        for estado in self.estados:
            resultado += f"{estado.nombre} "
        
        # Verificamos si el estado_aceptacion no es None antes de acceder a él
        if self.estado_aceptacion is not None:
            resultado += f"\nEstado de Aceptación: {self.estado_aceptacion.nombre}\n"
        else:
            resultado += "\nEstado de Aceptación: No definido\n"
        
        # Resto del código de representación...
        return resultado"""
    
    def __str__(self):
        resultado = "Estados: "
        for estado in self.estados:
            resultado += f"{estado.nombre} "
        
        # Verificamos si el estado_aceptacion es una lista
        if isinstance(self.estado_aceptacion, list):
            if self.estado_aceptacion:
                resultado += "\nEstados de Aceptación: " + ", ".join([estado.nombre for estado in self.estado_aceptacion]) + "\n"
            else:
                resultado += "\nEstados de Aceptación: No definidos\n"
        elif self.estado_aceptacion is not None:
            resultado += f"\nEstado de Aceptación: {self.estado_aceptacion.nombre}\n"
        else:
            resultado += "\nEstado de Aceptación: No definido\n"

        if self.estado_aceptacion is not None:
            resultado += f"\nEstado de Aceptación: {self.estado_aceptacion.nombre}\n"
        else:
            resultado += "\nEstado de Aceptación: No definido\n"
        
        resultado += f"Alfabeto: Σ = {self.alfabeto}\n\n"
        resultado += f"Expresion regular : {self.expresion_regular()}\n"
        resultado += "Transiciones:\n\n" + "\n".join(str(t) for t in self.transiciones) + "\n"
        
        return resultado 

    def agregar_estado(self, estado): #agregar dinamicamente estados nuevos si el afn creece
        if estado not in self.estados:
            self.estados.append(estado)


    def getID(self):
        return self.id

    def procesar_cadena(self, cadena):
        # Empezamos con el cierre epsilon del estado inicial
        estados_activados = self.obtener_cierre_epsilon({self.estado_inicial})

        # Procesar la cadena
        for simbolo in cadena:
            nuevos_estados = set()
            # Para cada estado actual, buscamos las transiciones correspondientes
            for estado in estados_activados:
                for transicion in self.transiciones:
                    if transicion.origen == estado and transicion.simbolo == simbolo:
                        nuevos_estados.add(transicion.destino)

            # Si no hay nuevos estados, la cadena no es aceptada
            if not nuevos_estados:
                return False

            # Obtener el cierre epsilon de los nuevos estados
            estados_activados = self.obtener_cierre_epsilon(nuevos_estados)

        # Verificamos si alguno de los estados alcanzados es un estado de aceptación
        for estado in estados_activados:
            if estado.es_aceptacion:
                return True

        # Si no llegamos a un estado de aceptación, la cadena no es aceptada
        return False

    def obtener_cierre_epsilon(self, estados):
        """Dado un conjunto de estados, devuelve su cierre epsilon (todos los estados alcanzables por epsilon)"""
        cierre = set(estados)  # Empezamos con los estados dados

        pila = list(estados)  # Usamos una pila para expandir el cierre epsilon
        while pila:
            estado = pila.pop()
            # Buscamos transiciones epsilon desde este estado
            for transicion in self.transiciones:
                if transicion.origen == estado and transicion.simbolo == 'ε':  # Solo transiciones epsilon
                    if transicion.destino not in cierre:
                        cierre.add(transicion.destino)
                        pila.append(transicion.destino)

        return cierre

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