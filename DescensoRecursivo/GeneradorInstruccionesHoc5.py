class GeneradorInstruccionesHoc5:
    def __init__(self, simbolos):
        self.simbolos = simbolos
        self.codigo = []
        self.temp_counter = 0
        self.etiqueta_counter = 0
        self.variables = {}

    def nueva_temp(self):
        temp = f"t{self.temp_counter}"
        self.temp_counter += 1
        return temp

    def nueva_etiqueta(self):
        etq = f"L{self.etiqueta_counter}"
        self.etiqueta_counter += 1
        return etq

    def analizar(self, arbol):
        self.codigo = []
        self.temp_counter = 0
        self.etiqueta_counter = 0
        self.variables = {}
        self.generar_codigo(arbol)
        return self.codigo

    def generar_codigo(self, nodo):
        tipo = nodo["nodo"]
        hijos = nodo.get("hijos", [])

        if tipo in ("Ep", "lista"):
            for hijo in hijos:
                self.generar_codigo(hijo)

        elif tipo == "inst":
            if len(hijos) >= 3 and hijos[0]["nodo"] == "id" and hijos[1]["nodo"] == "=":
                var = hijos[0].get("valor", "?")
                temp = self.generar_codigo(hijos[2])
                self.codigo.append(f"{var} = {temp}")
                self.variables[var] = 0

            elif hijos[0]["nodo"] == "print":
                expr = next((h for h in hijos if h["nodo"] == "expr"), None)
                if expr:
                    valor = self.generar_codigo(expr)
                    self.codigo.append(f"print({valor})")

            elif hijos[0]["nodo"] == "if":
                self.generar_if(hijos)

            elif hijos[0]["nodo"] == "while":
                self.generar_while(hijos)


            elif tipo == "inst" and hijos[0]["nodo"] == "for":
                self.generar_for(hijos)

            elif len(hijos) >= 1:
                self.generar_codigo(hijos[0])

        elif tipo == "bloque":
            if len(hijos) >= 2:
                self.generar_codigo(hijos[1])

        elif tipo == "elseParte":
            if len(hijos) >= 2 and hijos[0]["nodo"] == "else":
                self.generar_codigo(hijos[1])

        elif tipo == "expr":
            if len(hijos) == 1:
                return self.generar_codigo(hijos[0])
            elif len(hijos) == 3:
                op1 = self.generar_codigo(hijos[0])
                op = hijos[1]["nodo"]  # ← operador como nodo
                op2 = self.generar_codigo(hijos[2])
                temp = self.nueva_temp()
                self.codigo.append(f"{temp} = {op1} {op} {op2}")
                return temp

        elif tipo == "num":
            return nodo.get("valor", "?")

        elif tipo == "id":
            return nodo.get("valor", "?")

    def generar_if(self, hijos):
        if len(hijos) >= 5 and hijos[0]["nodo"] == "if":
            cond = self.generar_codigo(hijos[2])
            etq_falsa = self.nueva_etiqueta()
            etq_fin = self.nueva_etiqueta()

            self.codigo.append(f"ifFalse {cond} goto {etq_falsa}")
            self.generar_codigo(hijos[4])  # bloque del if

            # Verificamos si hay un else (hijos[5] existe y es 'else')
            if len(hijos) > 5 and hijos[5]["nodo"] == "else":
                self.codigo.append(f"goto {etq_fin}")
                self.codigo.append(f"{etq_falsa}:")
                self.generar_codigo(hijos[6])  # bloque del else
                self.codigo.append(f"{etq_fin}:")
            else:
                self.codigo.append(f"{etq_falsa}:")

    def generar_while(self, hijos):
        if len(hijos) >= 5:
            etiqueta_inicio = self.nueva_etiqueta()
            etiqueta_falso = self.nueva_etiqueta()

            self.codigo.append(f"{etiqueta_inicio}:")
            cond = self.generar_codigo(hijos[2])
            self.codigo.append(f"ifFalse {cond} goto {etiqueta_falso}")
            self.generar_codigo(hijos[4])
            self.codigo.append(f"goto {etiqueta_inicio}")
            self.codigo.append(f"{etiqueta_falso}:")

    def generar_for(self, hijos):
        if len(hijos) >= 13:
            # hijos esperados: for ( id = expr ; expr ; id = expr ) bloque

            # Inicialización: id = expr
            var_ini = hijos[2].get("valor")
            expr_ini = self.generar_codigo(hijos[4])
            self.codigo.append(f"{var_ini} = {expr_ini}")

            L_inicio = self.nueva_etiqueta()
            L_salida = self.nueva_etiqueta()

            self.codigo.append(f"{L_inicio}:")

            # Condición: expr
            cond = self.generar_codigo(hijos[6])
            self.codigo.append(f"ifFalse {cond} goto {L_salida}")

            # Cuerpo del bloque
            self.generar_codigo(hijos[12])

            # Incremento: id = expr
            var_inc = hijos[8].get("valor")
            expr_inc = self.generar_codigo(hijos[10])
            self.codigo.append(f"{var_inc} = {expr_inc}")

            # Ciclo
            self.codigo.append(f"goto {L_inicio}")
            self.codigo.append(f"{L_salida}:")



