

class ExpresionRegular:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.token_actual = self.tokens[self.i] if self.tokens else None

    def avanzar(self):
        self.i += 1
        self.token_actual = self.tokens[self.i] if self.i < len(self.tokens) else None

    def aceptar(self, token_esperado):
        if self.token_actual and self.token_actual.token == token_esperado:
            self.avanzar()
            return True
        return False

    def analizar(self):
        return self.E() and self.token_actual is None

    # E -> T E'
    def E(self):
        if not self.T():
            return False
        return self.Ep()

    # E' -> | T E' | ε
    def Ep(self):
        if self.token_actual and self.token_actual.token == 10:  # '|'
            self.avanzar()
            if not self.T():
                return False
            return self.Ep()
        return True

    # T -> C T'
    def T(self):
        if not self.C():
            return False
        return self.Tp()

    # T' -> . C T' | ε
    def Tp(self):
        if self.token_actual and self.token_actual.token == 20:  # '.'
            self.avanzar()
            if not self.C():
                return False
            return self.Tp()
        return True

    # C -> F C'
    def C(self):
        if not self.F():
            return False
        return self.Cp()

    # C' -> * C' | + C' | ? C' | ε
    def Cp(self):
        while self.token_actual and self.token_actual.token in (40, 30, 50):  # *, +, ?
            self.avanzar()
        return True

    # F -> ( E ) | símbolo
    def F(self):
        if self.token_actual is None:
            return False
        if self.token_actual.token == 60:  # '('
            self.avanzar()
            if not self.E():
                return False
            return self.aceptar(70)  # ')'
        elif self.token_actual.token == 80:  # símbolo
            self.avanzar()
            return True
        return False
def agregar_concatenacion(expresion):
    resultado = ""
    operadores = {'|', '*', '+', '?'}
    for i in range(len(expresion)):
        c1 = expresion[i]
        resultado += c1
        if i + 1 < len(expresion):
            c2 = expresion[i + 1]
            if (
                (c1.isalnum() or c1 == ')' or c1 in '*+?') and
                (c2.isalnum() or c2 == '(')
            ):
                resultado += '.'  # insertar concatenación implícita
    return resultado

def infija_a_postfija(expresion):
    precedencia = {'|': 1, '.': 2, '*': 3, '+': 3, '?': 3}
    salida = []
    pila = []

    expresion = agregar_concatenacion(expresion)

    for c in expresion:
        if c.isalnum():  # símbolo
            salida.append(c)
        elif c == '(':
            pila.append(c)
        elif c == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            pila.pop()  # quitar el '('
        elif c in precedencia:
            while (pila and pila[-1] != '(' and
                   precedencia.get(pila[-1], 0) >= precedencia[c]):
                salida.append(pila.pop())
            pila.append(c)

    while pila:
        salida.append(pila.pop())

    return ''.join(salida)

