class GeneradorInstruccionesPilaHoc5:
    def __init__(self, simbolos):
        self.simbolos = simbolos
        self.codigo = []
        self.etiqueta_counter = 0

    def nueva_etiqueta(self):
        etq = f"L{self.etiqueta_counter}"
        self.etiqueta_counter += 1
        return etq

    def analizar(self, arbol):
        self.codigo = []
        self.generar_codigo(arbol)
        self.codigo.append(('stop',))
        return self.codigo

    def generar_codigo(self, nodo):
        tipo = nodo["nodo"]
        hijos = nodo.get("hijos", [])

        if tipo == "Ep" or tipo == "lista":
            for hijo in hijos:
                self.generar_codigo(hijo)

        elif tipo == "inst":
            if len(hijos) >= 3 and hijos[0]["nodo"] == "id" and hijos[1]["nodo"] == "=":
                var = hijos[0]["valor"]
                self.generar_expresion(hijos[2])
                self.codigo.append(("varpush", var))
                self.codigo.append(("assign",))

            elif hijos[0]["nodo"] == "print":
                self.generar_expresion(hijos[2])
                self.codigo.append(("print",))

            elif hijos[0]["nodo"] == "if":
                self.generar_if(hijos)

            elif hijos[0]["nodo"] == "while":
                self.generar_while(hijos)

            elif hijos[0]["nodo"] == "for":
                self.generar_for(hijos)

        elif tipo == "bloque":
            self.generar_codigo(hijos[1])  # hijos = [{, lista, }]

    def generar_if(self, hijos):
        etq_else = self.nueva_etiqueta()
        etq_fin = self.nueva_etiqueta()

        self.generar_expresion(hijos[2])  # expr
        self.codigo.append(("jump_false", etq_else))

        self.generar_codigo(hijos[4])  # bloque del if

        self.codigo.append(("jump", etq_fin))
        self.codigo.append(("label", etq_else))

        if len(hijos) > 5:
            # hijos[5] = elseParte → hijos[1] es el bloque
            self.generar_codigo(hijos[5]["hijos"][1])

        self.codigo.append(("label", etq_fin))

    def generar_while(self, hijos):
        etq_inicio = self.nueva_etiqueta()
        etq_salida = self.nueva_etiqueta()

        self.codigo.append(("label", etq_inicio))
        self.generar_expresion(hijos[2])  # expr
        self.codigo.append(("jump_false", etq_salida))
        self.generar_codigo(hijos[4])  # bloque
        self.codigo.append(("jump", etq_inicio))
        self.codigo.append(("label", etq_salida))

    def generar_for(self, hijos):
        # hijos = ['for', '(', inst, ';', expr, ';', inst, ')', bloque]
        ini = hijos[2]
        condicion = hijos[4]
        incremento = hijos[6]
        bloque = hijos[8]

        etq_inicio = self.nueva_etiqueta()
        etq_fin = self.nueva_etiqueta()

        self.generar_codigo(ini)            # Inicialización
        self.codigo.append(("label", etq_inicio))
        self.generar_expresion(condicion)   # Condición
        self.codigo.append(("jump_false", etq_fin))
        self.generar_codigo(bloque)         # Cuerpo
        self.generar_codigo(incremento)     # Incremento
        self.codigo.append(("jump", etq_inicio))
        self.codigo.append(("label", etq_fin))

    def generar_expresion(self, nodo):
        tipo = nodo["nodo"]
        hijos = nodo.get("hijos", [])

        if tipo == "expr":
            if len(hijos) == 1:
                self.generar_expresion(hijos[0])
            elif len(hijos) == 3:
                self.generar_expresion(hijos[0])
                self.generar_expresion(hijos[2])
                op = hijos[1]["valor"]
                self.op_to_instr(op)
            elif len(hijos) == 2:  # negación: ! expr
                self.generar_expresion(hijos[1])
                self.codigo.append(("not",))

        elif tipo == "num":
            self.codigo.append(("constpush", float(nodo["valor"])))
        elif tipo == "id":
            self.codigo.append(("varpush", nodo["valor"]))
        elif tipo == "(":
            self.generar_expresion(hijos[1])  # ( expr )

    def op_to_instr(self, op):
        mapa_ops = {
            '+': 'add',
            '-': 'sub',
            '*': 'mul',
            '/': 'div',
            '>': 'gt',
            '<': 'lt',
            '>=': 'ge',
            '<=': 'le',
            '==': 'eq',
            '!=': 'ne',
            '&&': 'and',
            '!!': 'or',
        }
        if op in mapa_ops:
            self.codigo.append((mapa_ops[op],))
        else:
            self.codigo.append((op,))
