
from AnalizadorLexico import generar_cadena_simbólica,lexemas
from GuardarAFD import cargar_afds


afds = cargar_afds("AFDS.json")
afd = afds[-1]



class DescensoAritmeticas:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0  # índice actual
        self.token_actual = self.tokens[self.i] if self.tokens else None

    def avanzar(self):
        self.i += 1
        if self.i < len(self.tokens):
            self.token_actual = self.tokens[self.i]
        else:
            self.token_actual = None  # fin de entrada

    def aceptar(self, token_esperado):
        if self.token_actual and self.token_actual.token == token_esperado:
            self.avanzar()
            return True
        return False

    def E(self):
        if self.T():
            return self.Ep()
        return False

    def Ep(self):
        if self.token_actual and self.token_actual.token in (10, 20):  # + o -
            self.avanzar()
            if self.T():
                return self.Ep()
            return False
        return True  # ε

    def T(self):
        if self.F():
            return self.Tp()
        return False

    def Tp(self):
        if self.token_actual and self.token_actual.token in (30, 40):  # * o /
            self.avanzar()
            if self.F():
                return self.Tp()
            return False
        return True  # ε

    def F(self):
        if self.token_actual is None:
            return False
        if self.token_actual.token == 50:  # (
            self.avanzar()
            if self.E():
                if self.aceptar(60):  # )
                    return True
            return False
        elif self.token_actual.token == 70:  # num
            self.avanzar()
            return True
        return False

    def analizar(self):
        if self.E() and self.token_actual is None:
            return True
        return False

class DescensoAritmeticasPostfija:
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
        return {'ok': True, 's': s1}  # ε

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
        return {'ok': True, 's': s1}  # ε

    def F(self):
        if self.token_actual is None:
            return {'ok': False}
        if self.token_actual.token == 50:  # (
            self.avanzar()
            e = self.E()
            if not e['ok']:
                return {'ok': False}
            if self.aceptar(60):  # )
                return {'ok': True, 's': e['s']}
            return {'ok': False}
        elif self.token_actual.token == 70:  # num
            valor = self.token_actual.valor
            if valor is None:
                print(f"Error: token num sin valor en posición {self.token_actual.posicion}")
                return {'ok': False}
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
            return resultado['s'].strip()  # postfijo final
        return None

def evaluar_postfija(postfija):
    pila = []
    tokens = postfija.strip().split()

    for token in tokens:
        if token in '+-*/':
            b = pila.pop()
            a = pila.pop()
            if token == '+':
                pila.append(a + b)
            elif token == '-':
                pila.append(a - b)
            elif token == '*':
                pila.append(a * b)
            elif token == '/':
                pila.append(a / b)
        else:
            pila.append(float(token))  # admite enteros y decimales

    return pila[0] if pila else None


def convertir_postfija_simbolica_a_real(postfija_simbolica, tokens):
    partes = postfija_simbolica.split()
    resultado = []

    numeros = [t.lexema for t in tokens if t.token == 70]
    print("Números reales extraídos:", numeros)  # Debug

    indice_numero = 0

    for parte in partes:
        # Si el token está formado solo por 'D' y '.' (ejemplo: "D", "DD", "D.D")
        if all(c == 'D' or c == '.' for c in parte):
            if indice_numero < len(numeros):
                resultado.append(numeros[indice_numero])
                indice_numero += 1
            else:
                print("⚠️ Advertencia: más tokens simbólicos que números reales")
                resultado.append(parte)
        else:
            resultado.append(parte)

    return " ".join(resultado)




cadena = "(3932-293+39992)/7392"
cadenaSimbolica = generar_cadena_simbólica(cadena, afd)
tokens = lexemas(afd, cadena, cadenaSimbolica)

parser = DescensoAritmeticasPostfija(tokens)
postfija_simbolica = parser.analizar()  # Por ejemplo: "D D + D /"



print("Postfija simbólica:", postfija_simbolica)
print("Tokens:")
for t in tokens:
    print(f"  Lexema: {t.lexema}, Token: {t.token}")

postfija_real = convertir_postfija_simbolica_a_real(postfija_simbolica, tokens)
print("Postfija real:", postfija_real)

resultado = evaluar_postfija(postfija_real)
print("Resultado:", resultado)






"""
cadena = "(2+3)/4"
cadenaSimbolica = generar_cadena_simbólica(cadena, afd)
tokens = lexemas(afd, cadena, cadenaSimbolica)

parser = DescensoAritmeticasPostfija(tokens)
postfija = parser.analizar() #me devuelve D D + D / y nececito el valor real de mi cadnea 2 3 + 4 /

if postfija is not None:
    print("Cadena válida ✅")
    print("Notación postfija:", postfija)
    resultado = evaluar_postfija(postfija)
    print("Resultado:", resultado)
else:
    print("Cadena inválida ❌")"""