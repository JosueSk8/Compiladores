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
        return self.Ep(t['s'])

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
        return self.Tp(f['s'])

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
        if self.token_actual.token == 90:  # ++
            self.avanzar()
            if self.token_actual and self.token_actual.token == 120:  # id
                var = self.token_actual.lexema
                self.avanzar()
                return {'ok': True, 's': var + '++p '}  # ✅ CORREGIDO

        # Pre-decremento --id
        if self.token_actual.token == 100:  # --
            self.avanzar()
            if self.token_actual and self.token_actual.token == 120:
                var = self.token_actual.lexema
                self.avanzar()
                return {'ok': True, 's': var + '--p '}  # ✅ CORREGIDO

        # Función matemática
        if self.token_actual.token in self.funciones:
            func_token = self.token_actual.token
            func_nombre = self.funciones[func_token]
            self.avanzar()
            if self.aceptar(60):  # (
                expr = self.E()
                if expr['ok'] and self.aceptar(70):  # )
                    return {'ok': True, 's': expr['s'] + f'{func_nombre} '}
            return {'ok': False}

        # Paréntesis
        if self.aceptar(60):  # (
            expr = self.E()
            if expr['ok'] and self.aceptar(70):  # )
                return {'ok': True, 's': expr['s']}
            return {'ok': False}

        # Negación unaria
        if self.token_actual.token == 20:
            self.avanzar()
            f = self.F()
            if f['ok']:
                return {'ok': True, 's': f['s'] + 'neg '}
            return {'ok': False}

        # Post-incremento o variable
        if self.token_actual.token == 120:
            var = self.token_actual.lexema
            self.avanzar()
            if self.token_actual and self.token_actual.token == 90:  # ++
                self.avanzar()
                return {'ok': True, 's': var + '++s '}  # ✅ CORREGIDO
            if self.token_actual and self.token_actual.token == 100:  # --
                self.avanzar()
                return {'ok': True, 's': var + '--s '}  # ✅ CORREGIDO
            return {'ok': True, 's': var + ' '}  # variable simple

        # Constante o número
        if self.token_actual.token == 110:
            val = self.token_actual.lexema
            self.avanzar()
            return {'ok': True, 's': val + ' '}

        return {'ok': False}


    def op_token(self, token):
        return {
            10: '+ ',
            20: '- ',
            30: '* ',
            40: '/ '
        }.get(token, '')

    def analizar(self):
        resultado = self.E()
        if resultado and resultado.get('ok') and self.token_actual is None:
            return resultado['s'].strip()
        if self.token_actual:
            print(f"❌ Error descendente: Token inesperado '{self.token_actual.lexema}' (token {self.token_actual.token}) en posición {self.i}")
        else:
            print("❌ Error descendente: expresión incompleta o tokens de más.")
        return None
    
variables = {}

def leer_variable(nombre):
    return variables.get(nombre.strip(), 0)

def asignar_variable(nombre, valor):
    variables[nombre.strip()] = valor
    print(f"📝 {nombre.strip()} = {valor}")



def evaluar_postfija(postfija, variables=None):
    import math

    if variables is None:
        variables = {}

    def leer_variable(nombre):
        return variables.get(nombre.strip(), 0)

    def asignar_variable(nombre, valor):
        nombre = nombre.strip()
        variables[nombre] = valor
        print(f"📝 {nombre} = {valor}")

    pila = []
    tokens = postfija.strip().split()

    for token in tokens:
        if token.replace('.', '', 1).isdigit():
            pila.append(float(token))

        elif token.endswith('++s'):  # post-incremento
            var = token[:-3].strip()
            if var:
                val = leer_variable(var)
                pila.append(val)
                asignar_variable(var, val + 1)
                print(f"🔁 POSTINC: {var} antes = {val}, después = {val + 1}")
            else:
                print(f"❌ Error: variable no identificada en token '{token}'")

        elif token.endswith('--s'):  # post-decremento
            var = token[:-3].strip()
            if var:
                val = leer_variable(var)
                pila.append(val)
                asignar_variable(var, val - 1)
                print(f"🔁 POSTDEC: {var} antes = {val}, después = {val - 1}")
            else:
                print(f"❌ Error: variable no identificada en token '{token}'")

        elif token.endswith('++p'):  # pre-incremento
            var = token[:-3].strip()
            if var:
                val = leer_variable(var) + 1
                asignar_variable(var, val)
                pila.append(val)
                print(f"🔁 PREINC: {var} → {val}")
            else:
                print(f"❌ Error: variable no identificada en token '{token}'")

        elif token.endswith('--p'):  # pre-decremento
            var = token[:-3].strip()
            if var:
                val = leer_variable(var) - 1
                asignar_variable(var, val)
                pila.append(val)
                print(f"🔁 PREDEC: {var} → {val}")
            else:
                print(f"❌ Error: variable no identificada en token '{token}'")

        elif token in ['+', '-', '*', '/', '^']:
            if len(pila) < 2:
                print(f"❌ Error: operador '{token}' sin suficientes operandos.")
                return None
            b = pila.pop()
            a = pila.pop()
            if token == '+':
                pila.append(a + b)
            elif token == '-':
                pila.append(a - b)
            elif token == '*':
                pila.append(a * b)
            elif token == '/':
                pila.append(a / b if b != 0 else float('inf'))
            elif token == '^':
                pila.append(a ** b)

        elif token in ['sin', 'cos', 'tan', 'log', 'log10', 'sqrt', 'abs']:
            if not pila:
                print(f"❌ Error: función '{token}' sin operando.")
                return None
            a = pila.pop()
            func = getattr(math, token)
            pila.append(func(a))

        elif token.upper() in ['PI', 'EULER']:
            pila.append(math.pi if token.upper() == 'PI' else math.e)

        else:
            val = leer_variable(token)
            pila.append(val)

    return pila[-1] if pila else None






def corregir_tokens(tokens):
    i = 0
    while i < len(tokens) - 1:
        t1, t2 = tokens[i], tokens[i + 1]
        if t1.lexema == '+' and t2.lexema == '+':
            t1.lexema = '++'
            t1.token = 90
            del tokens[i + 1]
        elif t1.lexema == '-' and t2.lexema == '-':
            t1.lexema = '--'
            t1.token = 100
            del tokens[i + 1]
        else:
            i += 1

    for i, lex in enumerate(tokens):
        if lex.token == 120:
            texto = lex.lexema.lower()
            if texto in palabras_reservadas:
                lex.token = palabras_reservadas[texto]
            elif texto.upper() in DescensoFuncionesPostfija([]).constantes:
                lex.token = 110
            elif i + 1 < len(tokens) and tokens[i + 1].token == 80:
                lex.token = 120
            else:
                lex.token = 120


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
