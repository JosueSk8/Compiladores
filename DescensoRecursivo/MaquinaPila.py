import math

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
        print("\n💻 Ejecución paso a paso:\n" + "-" * 50)
        while self.pc < len(self.instrucciones):
            inst = self.instrucciones[self.pc]

            print(f"\n🔹 Paso {self.pc}:")
            print(f"   📥 Instrucción → {inst}")
            print(f"   📦 Pila antes  → {self.stack}")

            try:
                if inst[0] == 'constpush':
                    self.stack.append(float(inst[1]))

                elif inst[0] == 'varpush':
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

                elif inst[0] in ('sin', 'cos', 'tan', 'exp', 'log', 'log10', 'sqrt', 'int', 'abs'):
                    if not self.stack:
                        raise RuntimeError(f"Falta operando para '{inst[0]}'")
                    val = self.stack.pop()
                    if isinstance(val, str):
                        val = self.vars.get(val, 0)
                    resultado = getattr(math, inst[0])(val)
                    self.stack.append(resultado)

                elif inst[0] == 'jump':
                    self.pc = self.etiquetas[inst[1]]
                    print(f"   🔁 Saltando a etiqueta '{inst[1]}' → PC = {self.pc}")
                    continue

                elif inst[0] == 'jump_false':
                    if not self.stack:
                        raise RuntimeError("Falta condición para 'jump_false'")
                    cond = self.stack.pop()
                    if isinstance(cond, str):
                        cond = self.vars.get(cond, 0)
                    if not cond:
                        self.pc = self.etiquetas[inst[1]]
                        print(f"   ❗ Condición falsa. Saltando a '{inst[1]}' → PC = {self.pc}")
                        continue

                elif inst[0] == 'assign':
                    if len(self.stack) < 2:
                        raise RuntimeError("Faltan elementos para 'assign'")
                    varname = self.stack.pop()
                    val = self.stack.pop()
                    if not isinstance(varname, str):
                        raise RuntimeError(f"Se esperaba nombre de variable, no: {varname}")
                    self.vars[varname] = val
                    print(f"   📝 Asignación → {varname} = {val}")

                elif inst[0] == 'print':
                    if not self.stack:
                        raise RuntimeError("Falta valor para 'print'")
                    val = self.stack.pop()
                    if isinstance(val, str):
                        val = self.vars.get(val, val)
                    self.salida.append(str(val))
                    print(f"   🖨️ Salida → {val}")

                elif inst[0] == 'pop':
                    if not self.stack:
                        raise RuntimeError("Intento de 'pop' en pila vacía")
                    self.stack.pop()

                elif inst[0] == 'label':
                    pass  # Ya se manejó en el mapeo

                elif inst[0] == 'stop':
                    print("   ⛔ Programa detenido.")
                    break

                else:
                    raise RuntimeError(f"Instrucción no reconocida: {inst}")

            except Exception as e:
                raise RuntimeError(f"[ERROR en instrucción #{self.pc}]: {inst} -> {e}")

            print(f"   📦 Pila después → {self.stack}")
            print("-" * 50)
            self.pc += 1

        print("\n✅ Ejecución completada.")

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
