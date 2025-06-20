
import math


from AnalizadorLexico import lexemas, generar_cadena_simbólica
from almacen import cargar_afds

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
            'GAMMA': math.gamma(0.5) * math.sqrt(math.pi),  # Aprox constante gamma completa para 1/2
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

        # Operador unario: -F
        if self.token_actual.token == 20:  # token '-'
            self.avanzar()
            f = self.F()
            if f['ok']:
                return {'ok': True, 's': f['s'] + 'neg '}
            return {'ok': False}

        # Constantes matemáticas
        if self.token_actual.token == 80 and self.token_actual.lexema.upper() in self.constantes:
            nombre = self.token_actual.lexema.upper()
            self.avanzar()
            return {'ok': True, 's': nombre + ' '}

        # Función matemática
        if self.token_actual.token in self.funciones:
            nombre_func = self.funciones[self.token_actual.token]
            self.avanzar()
            if self.aceptar(60):  # (
                e = self.E()
                if not e['ok']:
                    return {'ok': False}
                if self.aceptar(70):  # )
                    return {'ok': True, 's': e['s'] + nombre_func + ' '}
               
            return {'ok': False}

        # Paréntesis
        if self.token_actual.token == 50:  # (
            self.avanzar()
            e = self.E()
            if not e['ok']:
                return {'ok': False}
            if self.aceptar(60):  # )
                return {'ok': True, 's': e['s']}
            return {'ok': False}
        
        
        # Número o constante como valor directo
        if self.token_actual.token in (70, 80):
            valor = self.token_actual.lexema
            self.avanzar()
            return {'ok': True, 's': valor + ' '}
        
        # Variable (id)
        if self.token_actual.token == 110:
            valor = self.token_actual.lexema
            self.avanzar()
            return {'ok': True, 's': valor + ' '}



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
        if resultado['ok'] and self.token_actual is None:
            return resultado['s'].strip()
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
        elif token in variables:
            pila.append(variables[token])  # uso de variable guardada
        else:
            pila.append(float(token))

    return pila[0] if pila else None

def corregir_tokens(tokens):
    for i, lex in enumerate(tokens):
        if lex.token == 120:
            texto = lex.lexema.lower()

            # Es palabra reservada como sin, cos, etc.
            if texto in palabras_reservadas:
                lex.token = palabras_reservadas[texto]

            # Es constante como PI, EULER, etc.
            elif texto.upper() in DescensoFuncionesPostfija([]).constantes:
                lex.token = 80  # tratamos como 'num'

            # Si es el primer token y va seguido de '=' → es variable (id)
            elif i + 1 < len(tokens) and tokens[i + 1].token == 110:
                lex.token = 110

            # Si no, también lo tratamos como variable
            else:
                lex.token = 110


# Diccionario para reemplazar funciones si se detectan como identificadores
palabras_reservadas = {
    "sin": 109,
    "cos": 101,
    "atan": 102,
    "exp": 103,
    "log": 104,
    "log10":105,
    "sqrt": 106,
    "int":107,
    "abs":108
}
variables = {}

def probar_cadena(cadena):
    afd = cargar_afds("AFDS.json")[-1]  # Usa el AFD HOCK 3
    cadenaSimbolica = generar_cadena_simbólica(cadena, afd)
    tokens = lexemas(afd, cadena, cadenaSimbolica, mostrar=True)  # mostrar en True para ver los tokens
    corregir_tokens(tokens) 

    tokens = [tok for tok in tokens if tok.token != 100]


    print("\n📦 Tokens detectados:")
    for lex in tokens:
        print(f"Lexema: '{lex.lexema}' | Token: {lex.token}")

    # Reemplazo de funciones matemáticas
    for lex in tokens:
        if lex.token == 80 and lex.lexema in palabras_reservadas:
            lex.token = palabras_reservadas[lex.lexema]

    print("\n🧪 Tokens después del reemplazo (si aplica):")
    for lex in tokens:
        print(f"Lexema: '{lex.lexema}' | Token: {lex.token}")

    if not tokens:
        print("⚠️ No se detectaron tokens.")
        return

    if len(tokens) >= 3 and tokens[0].token == 110 and tokens[1].token == 110:
        # Asignación: id = expr
        var_nombre = tokens[0].lexema
        tokens_expr = tokens[2:]
        print(f"\n✏️ Detectada asignación: {var_nombre} = ...")

        parser = DescensoFuncionesPostfija(tokens_expr)
        postfija = parser.analizar()
        print("📤 Postfija generada:", postfija)

        if postfija:
            valor = evaluar_postfija(postfija, variables)
            variables[var_nombre] = valor
            print(f"✅ {var_nombre} = {valor}")
        else:
            print("❌ Error sintáctico en la parte de la expresión.")
    else:
        print(f"\n🔍 No es asignación, se intentará evaluar como expresión:")
        parser = DescensoFuncionesPostfija(tokens)
        postfija = parser.analizar()
        print("📤 Postfija generada:", postfija)

        if postfija:
            valor = evaluar_postfija(postfija, variables)
            print(f"✅ Resultado: {valor}")
        else:
            print("❌ Error sintáctico en expresión directa.")

