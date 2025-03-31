

class Transicion:
    def __init__(self, origen, simbolo, destino):
        self.origen = origen
        self.simbolo = simbolo
        self.destino = destino


    def __str__(self):
        return f"{self.origen.nombre} --{self.simbolo}--> {self.destino.nombre}"
    
    def __repr__(self):
        return f"Transicion({self.origen}, {self.simbolo}, {self.destino})"

    def to_dict(self):
        return {
            "origen": self.origen.nombre if hasattr(self.origen, "nombre") else self.origen,
            "simbolo": self.simbolo,
            "destino": self.destino.nombre if hasattr(self.destino, "nombre") else self.destino
        }
