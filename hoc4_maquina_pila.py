import math

pila = []
variables = {}

def constpush(valor):
    constantes = {
        'PI': math.pi,
        'EULER': math.e,
        'GAMMA': math.gamma(0.5) * math.sqrt(math.pi),
        'DEG': 180.0 / math.pi,
        'PHI': (1 + math.sqrt(5)) / 2
    }
    if isinstance(valor, str) and valor in constantes:
        pila.append(constantes[valor])
    else:
        pila.append(valor)

def varpush(nombre):
    pila.append(nombre)

def eval_():
    nombre = pila.pop()
    valor = variables.get(nombre, 0)
    pila.append(valor)

def add():
    b = pila.pop()
    a = pila.pop()
    pila.append(a + b)

def sub():
    b = pila.pop()
    a = pila.pop()
    pila.append(a - b)

def mul():
    b = pila.pop()
    a = pila.pop()
    pila.append(a * b)

def div():
    b = pila.pop()
    a = pila.pop()
    pila.append(a / b)

def power():
    b = pila.pop()
    a = pila.pop()
    pila.append(a ** b)

def negate():
    a = pila.pop()
    pila.append(-a)

def assign():
    nombre = pila.pop()
    valor = pila.pop()
    variables[nombre] = valor

def pop_():
    if pila:  # ✅ Solo hacer pop si hay algo
        pila.pop()


def stop():
    return "STOP"

def ejecutar(codigo):
    for inst in codigo:
        op = inst[0]
        arg = inst[1] if len(inst) > 1 else None

        print(f"\n▶ Ejecutando: {op} {arg if arg is not None else ''}")  # ✅ AÑADIDO
        print(f"📌 Pila antes: {pila}")  # ✅ AÑADIDO

        if op == 'constpush': constpush(arg)
        elif op == 'varpush': varpush(arg)
        elif op == 'eval': eval_()
        elif op == 'add': add()
        elif op == 'sub': sub()
        elif op == 'mul': mul()
        elif op == 'div': div()
        elif op == 'power': power()
        elif op == 'neg': negate()
        elif op == 'assign': assign()
        elif op == 'pop': pop_()
        elif op in ('sin', 'cos', 'atan', 'exp', 'log', 'log10', 'sqrt', 'abs'):
            a = pila.pop()
            pila.append(getattr(math, op)(a))
        elif op == 'int':
            a = pila.pop()
            pila.append(int(a))
        elif op == 'stop': 
            print("✅ Fin de ejecución.")  # ✅ AÑADIDO
            break

        print(f"📦 Pila después: {pila}")  # ✅ AÑADIDO
