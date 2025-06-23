class MaquinaPila:
    def __init__(self, instrucciones):
        self.instrucciones = instrucciones
        self.stack = []
        self.vars = {}
        self.etiquetas = {}
        self.pc = 0
        self.salida = []

    def ejecutar(self):
        # Mapeo de etiquetas
        for i, inst in enumerate(self.instrucciones):
            if inst[0] == 'label':
                self.etiquetas[inst[1]] = i

        self.pc = 0
        while self.pc < len(self.instrucciones):
            inst = self.instrucciones[self.pc]

            # DEBUG opcional
            print(f"[{self.pc}] Ejecutando: {inst} | Pila: {self.stack}")

            try:
                if inst[0] == 'constpush':
                    self.stack.append(float(inst[1]))

                elif inst[0] == 'varpush':
                    # Empuja solo el nombre como string
                    self.stack.append(inst[1])

                elif inst[0] in ('add', 'sub', 'mul', 'div', 'gt', 'lt', 'ge', 'le', 'eq', 'ne', 'and', 'or'):
                    if len(self.stack) < 2:
                        raise RuntimeError(f"Faltan operandos para '{inst[0]}'")

                    b = self.stack.pop()
                    a = self.stack.pop()

                    if isinstance(a, str):
                        a = self.vars.get(a, 0)
                    if isinstance(b, str):
                        b = self.vars.get(b, 0)

                    resultado = self.operacion(inst[0], a, b)
                    self.stack.append(resultado)

                elif inst[0] == 'not':
                    if not self.stack:
                        raise RuntimeError("Falta operando para 'not'")
                    val = self.stack.pop()
                    if isinstance(val, str):
                        val = self.vars.get(val, 0)
                    self.stack.append(not val)

                elif inst[0] == 'jump':
                    self.pc = self.etiquetas[inst[1]]
                    continue

                elif inst[0] == 'jump_false':
                    if not self.stack:
                        raise RuntimeError("Falta condición para 'jump_false'")
                    cond = self.stack.pop()
                    if isinstance(cond, str):
                        cond = self.vars.get(cond, 0)
                    if not cond:
                        self.pc = self.etiquetas[inst[1]]
                        continue

                elif inst[0] == 'assign':
                    if len(self.stack) < 2:
                        raise RuntimeError("Faltan elementos para 'assign'")
                    varname = self.stack.pop()
                    val = self.stack.pop()
                    if not isinstance(varname, str):
                        raise RuntimeError(f"Se esperaba nombre de variable, no: {varname}")
                    self.vars[varname] = val

                elif inst[0] == 'print':
                    if not self.stack:
                        raise RuntimeError("Falta valor para 'print'")
                    val = self.stack.pop()
                    if isinstance(val, str):
                        val = self.vars.get(val, val)
                    self.salida.append(str(val))
                    print(">>>", val)

                elif inst[0] == 'pop':
                    if not self.stack:
                        raise RuntimeError("Intento de 'pop' en pila vacía")
                    self.stack.pop()

                elif inst[0] == 'label':
                    pass

                elif inst[0] == 'stop':
                    break

                else:
                    raise RuntimeError(f"Instrucción no reconocida: {inst}")

            except Exception as e:
                raise RuntimeError(f"[ERROR en instrucción #{self.pc}]: {inst} -> {e}")

            self.pc += 1

    def operacion(self, op, a, b):
        if op == 'add': return a + b
        if op == 'sub': return a - b
        if op == 'mul': return a * b
        if op == 'div': return a / b
        if op == 'gt':  return a > b
        if op == 'lt':  return a < b
        if op == 'ge':  return a >= b
        if op == 'le':  return a <= b
        if op == 'eq':  return a == b
        if op == 'ne':  return a != b
        if op == 'and': return a and b
        if op == 'or':  return a or b
        raise RuntimeError(f"Operación no soportada: {op}")
