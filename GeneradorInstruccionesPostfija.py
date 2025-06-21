class GeneradorInstruccionesPostfija:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0
        self.token_actual = self.tokens[self.i] if self.tokens else None
        self.codigo = []
        self.funciones = {
            109: 'sin', 101: 'cos', 102: 'atan', 103: 'exp',
            104: 'log', 105: 'log10', 106: 'sqrt', 107: 'int', 108: 'abs'
        }
        self.constantes = {'PI', 'EULER', 'GAMMA', 'DEG', 'PHI'}

    def avanzar(self):
        self.i += 1
        self.token_actual = self.tokens[self.i] if self.i < len(self.tokens) else None

    def aceptar(self, token_esperado):
        if self.token_actual and self.token_actual.token == token_esperado:
            self.avanzar()
            return True
        return False

    def E(self):
        if not self.T():
            return False
        return self.Ep()

    def Ep(self):
        while self.token_actual and self.token_actual.token in (10, 20):
            op = self.token_actual.token
            self.avanzar()
            if not self.T():
                return False
            self.codigo.append(('add',) if op == 10 else ('sub',))
        return True

    def T(self):
        if not self.F():
            return False
        return self.Tp()

    def Tp(self):
        while self.token_actual and self.token_actual.token in (30, 40):
            op = self.token_actual.token
            self.avanzar()
            if not self.F():
                return False
            self.codigo.append(('mul',) if op == 30 else ('div',))
        return True

    def F(self):
        if self.token_actual is None:
            return False

        if self.token_actual.token == 20:
            self.avanzar()
            if not self.F():
                return False
            self.codigo.append(('neg',))
            return True

        if self.token_actual.token == 60:
            self.avanzar()
            if not self.E():
                return False
            return self.aceptar(70)

        if self.token_actual.token == 80:
            val = self.token_actual.lexema.upper()
            self.codigo.append(('constpush', val if val in self.constantes else float(self.token_actual.lexema)))
            self.avanzar()
            return True

        if self.token_actual.token == 110:
            nombre = self.token_actual.lexema
            self.codigo.append(('varpush', nombre))
            self.codigo.append(('eval',))
            self.avanzar()
            return True

        if self.token_actual.token in self.funciones:
            func_nombre = self.funciones[self.token_actual.token]
            self.avanzar()
            if not self.aceptar(60): return False
            if not self.E(): return False
            if not self.aceptar(70): return False
            self.codigo.append((func_nombre,))
            return True

        return False

    def analizar(self):
        ok = self.E()
        if ok and self.token_actual is None:
            return self.codigo
        return None
