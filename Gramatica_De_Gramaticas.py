from almacen import AFD_GRAMATICA
from AnalizadorLexico import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.actual = self.tokens[self.i] if self.tokens else None

    def avanzar(self):
        self.i += 1
        if self.i < len(self.tokens):
            self.actual = self.tokens[self.i]
        else:
            self.actual = None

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
        print("¡Gramática válida!")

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
        if self.actual and self.actual.tipo == "SIMBOLO":
            self.esperar("SIMBOLO")
            self.SecSimbolosP()
        else:
            # ε
            return

    def SecSimbolosP(self):
        if self.actual and self.actual.tipo == "SIMBOLO":
            self.esperar("SIMBOLO")
            self.SecSimbolosP()
        else:
            # ε
            return

#Ejemplos
cadena = "S->aAb|B;A->c;"
#cadena = "E->E+T|T;T->T*F|F;F->(E)|a;" #Error Lexico en los parentesis *
#cadena = "S->La|Lb|Lc;A->Ld|e;"
#cadena = "S->LLL|L;A->LD|L;"

cadenaSimbolica = generar_cadena_simbólica(cadena,AFD_GRAMATICA)
tokens = lexemas(AFD_GRAMATICA,cadena,cadenaSimbolica)

parser = Parser(tokens)

parser.analizar()