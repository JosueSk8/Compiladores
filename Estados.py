

class Estado:
    contador = 0  # Contador para nombres de estados únicos

    def __init__(self, es_aceptacion=False):
        self.nombre = f"q{Estado.contador}"  # Nombre único
        Estado.contador += 1
        self.es_aceptacion = es_aceptacion

    def __str__(self):
        #return f"Estado: ({self.nombre}, Aceptación: {self.es_aceptacion})"
        return self.nombre

