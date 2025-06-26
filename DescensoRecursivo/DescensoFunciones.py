import math


class DescensoFuncionesPostfija:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.token_actual = self.tokens[self.i] if self.tokens else None
        self.funciones = {
            109: 'sin',
            101: 'cos',
            102: 'atan',
            103: 'exp',
            104: 'log',
            105: 'log10',
            106: 'sqrt',
            107: 'int',
            108: 'abs'
        }
        self.constantes = {
            'PI': math.pi,
            'EULER': math.e,
            'GAMMA': math.gamma(0.5) * math.sqrt(math.pi),
            'DEG': 180.0 / math.pi,
            'PHI': (1 + math.sqrt(5)) / 2
        }

    def avanzar(self):
        self.i += 1
        self.token_actual = self.tokens[self.i] if self.i < len(self.tokens) else None

    def aceptar(self, token_esperado):
        if self.token_actual and self.token_actual.token == token_esperado:
            self.avanzar()
            return True
        return False

    def E(self):
        t = self.T()
        if not t['ok']:
            return {'ok': False}
        ep = self.Ep(t['s'])
        return ep

    def Ep(self, s1):
        if self.token_actual and self.token_actual.token in (10, 20):  # + o -
            op = self.token_actual.token
            self.avanzar()
            t = self.T()
            if not t['ok']:
                return {'ok': False}
            s2 = s1 + t['s'] + self.op_token(op)
            return self.Ep(s2)
        return {'ok': True, 's': s1}

    def T(self):
        f = self.F()
        if not f['ok']:
            return {'ok': False}
        tp = self.Tp(f['s'])
        return tp

    def Tp(self, s1):
        if self.token_actual and self.token_actual.token in (30, 40):  # * o /
            op = self.token_actual.token
            self.avanzar()
            f = self.F()
            if not f['ok']:
                return {'ok': False}
            s2 = s1 + f['s'] + self.op_token(op)
            return self.Tp(s2)
        return {'ok': True, 's': s1}

    def F(self):
        if self.token_actual is None:
            return {'ok': False}

        # Pre-incremento ++id
        if self.token_actual.token == 90:  # '++'
            self.avanzar()
            if self.token_actual.token == 120:
                var = self.token_actual.lexema
                self.avanzar()
                return {'ok': True, 's': var + ' ++p '}  # p: prefix
            return {'ok': False}

        # Pre-decremento --id
        if self.token_actual.token == 100:  # '--'
            self.avanzar()
            if self.token_actual.token == 120:
                var = self.token_actual.lexema
                self.avanzar()
                return {'ok': True, 's': var + ' --p '}
            return {'ok': False}

        # Post-incremento id++
        if self.token_actual.token == 120:
            var = self.token_actual.lexema
            self.avanzar()
            if self.token_actual and self.token_actual.token == 90:  # '++'
                self.avanzar()
                return {'ok': True, 's': var + ' ++s '}  # s: suffix
            if self.token_actual and self.token_actual.token == 100:  # '--'
                self.avanzar()
                return {'ok': True, 's': var + ' --s '}
            return {'ok': True, 's': var + ' '}  # solo variable sin incremento


    def op_token(self, token):
        return {
            10: '+ ',
            20: '- ',
            30: '* ',
            40: '/ '
        }.get(token, '')

    def analizar(self):
        resultado = self.E()
        if resultado and isinstance(resultado, dict) and resultado.get('ok') and self.token_actual is None:
            return resultado['s'].strip()
    
        # Imprimir dónde falló (si hay token actual)
        if self.token_actual:
            print(f"❌ Error descendente: Token inesperado '{self.token_actual.lexema}' (token {self.token_actual.token}) en posición {self.i}")
        else:
            print("❌ Error descendente: expresión incompleta o tokens de más.")
    
        return None




def evaluar_postfija(postfija, variables=None):
    if variables is None:
        variables = {}

    pila = []
    tokens = postfija.strip().split()
    constantes = {
        'PI': math.pi,
        'EULER': math.e,
        'GAMMA': math.gamma(0.5) * math.sqrt(math.pi),
        'DEG': 180.0 / math.pi,
        'PHI': (1 + math.sqrt(5)) / 2
    }

    for token in tokens:
        if token in '+-*/':
            b = pila.pop()
            a = pila.pop()
            pila.append(eval(f'{a}{token}{b}'))
        elif token == 'neg':
            a = pila.pop()
            pila.append(-a)
        elif token in ('sin', 'cos', 'atan', 'exp', 'log', 'log10', 'sqrt'):
            a = pila.pop()
            func = getattr(math, token)
            pila.append(func(a))
        elif token == 'int':
            a = pila.pop()
            pila.append(int(a))
        elif token == 'abs':
            a = pila.pop()
            pila.append(abs(a))
        elif token in constantes:
            pila.append(constantes[token])
        elif token.endswith('++p'):
            var = token[:-4]
            variables[var] += 1
            pila.append(variables[var])
        elif token.endswith('--p'):
            var = token[:-4]
            variables[var] -= 1
            pila.append(variables[var])
        elif token.endswith('++s'):
            var = token[:-4]
            pila.append(variables[var])
            variables[var] += 1
        elif token.endswith('--s'):
            var = token[:-4]
            pila.append(variables[var])
            variables[var] -= 1
        elif token in variables:
            pila.append(variables[token])
        else:
            pila.append(float(token))


    return pila[0] if pila else None

def corregir_tokens(tokens):
    for i, lex in enumerate(tokens):
        if lex.token == 120:  # Token para identificadores/letras (L)
            texto = lex.lexema.lower()

            # Es palabra reservada: sin, cos, etc.
            if texto in palabras_reservadas:
                lex.token = palabras_reservadas[texto]

            # Es constante matemática: PI, EULER, etc.
            elif texto.upper() in DescensoFuncionesPostfija([]).constantes:
                lex.token = 110  # Se trata como número

            # Si va seguido de '=' → es variable en asignación
            elif i + 1 < len(tokens) and tokens[i + 1].token == 80:  # '=' tiene token 80
                lex.token = 120  # sigue siendo 'id'

            else:
                lex.token = 120  # nombre de variable o uso común

palabras_reservadas = {
    "sin": 109,
    "cos": 101,
    "atan": 102,
    "exp": 103,
    "log": 104,
    "log10": 105,
    "sqrt": 106,
    "int": 107,
    "abs": 108
}
