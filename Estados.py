

class Estado:
    contador = 0  # Contador para nombres de estados únicos

    def __init__(self, es_aceptacion=False,nombre = None):

        if nombre:
            self.nombre = nombre
        else:

            self.nombre = f"q{Estado.contador}"  # Nombre único
            Estado.contador += 1



        self.token = None
        self.es_aceptacion = es_aceptacion

    def __str__(self):
        return f"{self.nombre}, Aceptación: {self.es_aceptacion}"
        #return self.nombre

    def __repr__(self):
        return self.nombre  # Ahora imprime solo "q0", "q1", etc.

    def __lt__(self, otro):
        return int(self.nombre[1:]) < int(otro.nombre[1:])  # Comparación numérica

    def setToken(self,token):
        self.token = token

    def getToken(self):
        return self.token
    
    def to_dict(self):
        return {
            "estado": self.nombre,              
            "es_aceptacion": self.es_aceptacion 
        }

     