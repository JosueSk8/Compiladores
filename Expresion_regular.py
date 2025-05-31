import Menu_Thomson as Thomson

"""Crear un analizador lexico ya con los tokens asociados desce automatas ya definido e
en el  sistema y con la el metodo yylex regresar esos tokens"""

# Diccionario para tokenizar los símbolos
token_map = {
    '|': 10,
    '.': 20,
    '+': 30,
    '*': 40,
    '?': 50,
    '(': 60,
    ')': 70
}

def tokenizar(expresion):
    tokens = []
    for c in expresion:
        if c in token_map:
            tokens.append((token_map[c], None))
        elif c.isalnum():  # símbolo alfanumérico
            tokens.append((80, c))
        elif c == ' ':
            continue  # ignora espacios
        else:
            raise ValueError(f"Caracter no reconocido: {c}")
    return tokens


class PostfijoParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def parse(self):
        result = self.E()
        if self.pos != len(self.tokens):
            raise ValueError("Tokens inesperados al final de la expresión")
        return result

    def E(self):
        result = self.T()
        while self.peek() == 10:  # OR '|'
            self.consume(10)
            right = self.T()
            result += right + '|'
        return result

    def T(self):
        result = self.C()
        while self.peek() == 20:  # concatenación '.'
            self.consume(20)
            right = self.C()
            result += right + '.'
        return result

    def C(self):
        result = self.F()
        while self.peek() in (30, 40, 50):  # '+', '*', '?'
            op = self.peek()
            self.consume(op)
            if op == 30:
                result += '+'
            elif op == 40:
                result += '*'
            elif op == 50:
                result += '?'
        return result

    def F(self):
        if self.peek() == 60:  # '('
            self.consume(60)
            result = self.E()
            self.consume(70)  # ')'
            return result
        elif self.peek() == 80:  # símbolo
            val = self.tokens[self.pos][1]
            self.consume(80)
            return val
        else:
            raise ValueError(f"Token inesperado {self.peek()} en la posición {self.pos}")

    def peek(self):
        return self.tokens[self.pos][0] if self.pos < len(self.tokens) else None

    def consume(self, expected_token):
        if self.peek() == expected_token:
            self.pos += 1
        else:
            raise ValueError(f"Se esperaba token {expected_token}, se encontró {self.peek()}")


def construir_AFN(expresion):
    """Construye un AFN desde la expresión regular en cadena"""
    tokens = tokenizar(expresion)

    parser = PostfijoParser(tokens)
    postfix = parser.parse()
    print("Expresión en postfijo:", postfix)  # Para debug

    pila = []

    for char in postfix:
        if char.isalnum():  # símbolo literal
            afn = Thomson.crear_Afn(char)
            afn.tipo = "BASICO"
            afn.operandos = [char]
            pila.append(afn)
        elif char == '.':
            afn2 = pila.pop()
            afn1 = pila.pop()
            nuevo_afn = Thomson.operador_concatenacion(afn1, afn2)
            nuevo_afn.tipo = "CONCATENACION"
            nuevo_afn.operandos = [afn1, afn2]
            pila.append(nuevo_afn)
        elif char == '|':
            afn2 = pila.pop()
            afn1 = pila.pop()
            nuevo_afn = Thomson.union_afn(afn1, afn2)
            nuevo_afn.tipo = "UNION"
            nuevo_afn.operandos = [afn1, afn2]
            pila.append(nuevo_afn)
        elif char == '*':
            afn = pila.pop()
            nuevo_afn = Thomson.cierre_kleene(afn)
            nuevo_afn.tipo = "KLEENE"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)
        elif char == '+':
            afn = pila.pop()
            nuevo_afn = Thomson.operador_mas(afn)
            nuevo_afn.tipo = "MAS"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)
        elif char == '?':
            afn = pila.pop()
            nuevo_afn = Thomson.operador_integorracion(afn)
            nuevo_afn.tipo = "OPCIONAL"
            nuevo_afn.operandos = [afn]
            pila.append(nuevo_afn)

    return pila.pop()

