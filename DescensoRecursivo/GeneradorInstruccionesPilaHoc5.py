import math

class GeneradorInstruccionesPilaHoc5:
    def __init__(self, simbolos):
        self.simbolos = simbolos
        self.codigo = []
        self.etiqueta_counter = 0
        self.funciones = {
            'sin': 'sin', 'cos': 'cos', 'tan': 'tan', 'exp': 'exp',
            'log': 'log', 'log10': 'log10', 'sqrt': 'sqrt',
            'int': 'int', 'abs': 'abs'
        }
        self.constantes = {
            'PI': math.pi, 'EULER': math.e, 'GAMMA': 0.57721,
            'DEG': 57.295779, 'PHI': 1.618033
        }

    def nueva_etiqueta(self):
        etq = f"L{self.etiqueta_counter}"
        self.etiqueta_counter += 1
        return etq

    def analizar(self, arbol):
        self.codigo = []
        self.generar_codigo(arbol)
        self.codigo.append(("stop",))
        return self.codigo

    def generar_codigo(self, nodo):
        tipo = nodo["nodo"]
        hijos = nodo.get("hijos", [])

        if tipo in ("Ep", "lista"):
            for hijo in hijos:
                self.generar_codigo(hijo)

        elif tipo == "inst":
            if len(hijos) >= 3 and hijos[0]["nodo"] == "id" and hijos[1]["nodo"] == "=":
                var = hijos[0]["valor"]
                self.generar_expresion(hijos[2])
                self.codigo.append(("varpush", var))
                self.codigo.append(("assign",))

            elif len(hijos) == 3 and hijos[1]["nodo"] == "++":
                var = hijos[0]["valor"]
                self.codigo.append(("varpush", var))
                self.codigo.append(("constpush", 1.0))
                self.codigo.append(("add",))
                self.codigo.append(("varpush", var))
                self.codigo.append(("assign",))

            elif len(hijos) == 3 and hijos[1]["nodo"] == "--":
                var = hijos[0]["valor"]
                self.codigo.append(("varpush", var))
                self.codigo.append(("constpush", 1.0))
                self.codigo.append(("sub",))
                self.codigo.append(("varpush", var))
                self.codigo.append(("assign",))

            elif len(hijos) == 3 and hijos[1]["nodo"] in ('+=', '-=', '*=', '/='):
                op = hijos[1]["nodo"]
                var = hijos[0]["valor"]
                self.codigo.append(("varpush", var))
                self.generar_expresion(hijos[2])
                opmap = {'+=': 'add', '-=': 'sub', '*=': 'mul', '/=': 'div'}
                self.codigo.append((opmap[op],))
                self.codigo.append(("varpush", var))
                self.codigo.append(("assign",))

            elif hijos[0]["nodo"] == "print":
                self.generar_expresion(hijos[2])
                self.codigo.append(("print",))

            elif hijos[0]["nodo"] == "if":
                self.generar_if(hijos)

            elif hijos[0]["nodo"] == "while":
                self.generar_while(hijos)

        elif tipo == "bloque":
            self.generar_codigo(hijos[1])

    def generar_if(self, hijos):
        etq_else = self.nueva_etiqueta()
        etq_fin = self.nueva_etiqueta()

        self.generar_expresion(hijos[2])
        self.codigo.append(("jump_false", etq_else))
        self.generar_codigo(hijos[4])
        self.codigo.append(("jump", etq_fin))
        self.codigo.append(("label", etq_else))

        if len(hijos) > 5 and hijos[5]["nodo"] == "else":
            hijos_else = hijos[5].get("hijos", [])
            if len(hijos_else) >= 2:
                self.generar_codigo(hijos_else[1])

        self.codigo.append(("label", etq_fin))

    def generar_while(self, hijos):
        etq_inicio = self.nueva_etiqueta()
        etq_salida = self.nueva_etiqueta()

        self.codigo.append(("label", etq_inicio))
        self.generar_expresion(hijos[2])
        self.codigo.append(("jump_false", etq_salida))
        self.generar_codigo(hijos[4])
        self.codigo.append(("jump", etq_inicio))
        self.codigo.append(("label", etq_salida))

    def generar_expresion(self, nodo):
        tipo = nodo["nodo"]
        hijos = nodo.get("hijos", [])

        # Funciones como sin(…), cos(…), etc.
        if tipo == "expr" and len(hijos) == 4:
            posible_func = hijos[0]
            if posible_func["nodo"] in self.funciones and hijos[1]["nodo"] == "(" and hijos[3]["nodo"] == ")":
                self.generar_expresion(hijos[2])
                self.codigo.append((posible_func["nodo"],))
                return

        if tipo == "expr":
            if len(hijos) == 1:
                self.generar_expresion(hijos[0])
            elif len(hijos) == 3:
                self.generar_expresion(hijos[0])
                self.generar_expresion(hijos[2])
                op = hijos[1]["valor"]
                self.op_to_instr(op)
            elif len(hijos) == 2:
                self.generar_expresion(hijos[1])
                self.codigo.append(("not",))

        elif tipo == "num":
            self.codigo.append(("constpush", float(nodo["valor"])))
        elif tipo == "id":
            self.codigo.append(("varpush", nodo["valor"]))
        elif tipo == "(" and len(hijos) == 3:
            self.generar_expresion(hijos[1])
        elif tipo in self.constantes:
            self.codigo.append(("constpush", self.constantes[tipo]))

    def op_to_instr(self, op):
        mapa_ops = {
            '+': 'add', '-': 'sub', '*': 'mul', '/': 'div',
            '>': 'gt', '<': 'lt', '>=': 'ge', '<=': 'le',
            '==': 'eq', '!=': 'ne', '&&': 'and', '!!': 'or'
        }
        if op in mapa_ops:
            self.codigo.append((mapa_ops[op],))
        else:
            raise RuntimeError(f"Operador desconocido: {op}")
