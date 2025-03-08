

class Transicion:
    def __init__(self, origen, simbolo, destino):
        self.origen = origen
        self.simbolo = simbolo
        self.destino = destino




    def __str__(self):
        return f"{self.origen.nombre} --{self.simbolo}--> {self.destino.nombre}"
        #return self.simbolo
