
class Gramatica:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.actual = self.tokens[self.i] if self.tokens else None

    """def avanzar(self):
        self.i += 1
        if self.i < len(self.tokens):
            self.actual = self.tokens[self.i]
        else:
            self.actual = None"""

    def avanzar(self):
        self.i += 1
        while self.i < len(self.tokens) and self.tokens[self.i].tipo == "ESPACIO":
            self.i += 1
        self.actual = self.tokens[self.i] if self.i < len(self.tokens) else None

    def aceptar(self, tipo):
        if self.actual and self.actual.tipo == tipo:
            self.avanzar()
            return True
        return False

    def esperar(self, tipo):
        if not self.aceptar(tipo):
            raise SyntaxError(f"Se esperaba {tipo}, pero se encontró {self.actual}")

    def analizar(self):
        self.G()
        if self.actual is not None:
            raise SyntaxError("Tokens restantes inesperados")
        print("¡Gramática válida!\n\n")

    def G(self):
        self.ListaReglas()

    def ListaReglas(self):
        self.Reglas()
        self.esperar("PYC")
        self.ListaReglasP()

    def ListaReglasP(self):
        if self.actual and self.actual.tipo == "SIMBOLO":
            self.Reglas()
            self.esperar("PYC")
            self.ListaReglasP()
        else:
            # ε
            return

    def Reglas(self):
        self.LadoIzquierdo()
        self.esperar("FLECHA")
        self.LadosDerechos()

    def LadoIzquierdo(self):
        self.esperar("SIMBOLO")

    def LadosDerechos(self):
        self.LadoDerecho()
        self.LadosDerechosP()

    def LadosDerechosP(self):
        if self.aceptar("OR"):
            self.LadoDerecho()
            self.LadosDerechosP()
        else:
            # ε
            return

    def LadoDerecho(self):
        self.SecSimbolos()

    def SecSimbolos(self):
        if self.actual and self.actual.tipo in ["SIMBOLO", "ESPACIO"]:
            self.esperar(self.actual.tipo)
            self.SecSimbolosP()
        else:
            return  # ε

    def SecSimbolosP(self):
        if self.actual and self.actual.tipo in ["SIMBOLO", "ESPACIO"]:
            self.esperar(self.actual.tipo)
            self.SecSimbolosP()
        else:
            return  # ε


