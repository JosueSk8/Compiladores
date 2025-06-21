class GeneradorInstruccionesHoc5:
    def __init__(self, simbolos):
        self.simbolos = simbolos  # Diccionario de símbolos si lo necesitas (ej. mapa de tokens inverso)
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
        self.generar_codigo(arbol)
        return self.codigo

    def generar_codigo(self, nodo):
        tipo = nodo["nodo"]
        hijos = nodo.get("hijos", [])

        if tipo == "Ep":
            for hijo in hijos:
                self.generar_codigo(hijo)

        elif tipo == "lista":
            for hijo in hijos:
                self.generar_codigo(hijo)

        elif tipo == "inst":
            if hijos[0]["nodo"] == "id" and hijos[1]["nodo"] == "=":
                var = hijos[0]["valor"]
                temp = self.generar_codigo(hijos[2])
                self.codigo.append(f"{var} = {temp}")
                self.variables[var] = 0
            elif hijos[0]["nodo"] == "print":
                valor = self.generar_codigo(hijos[2])
                self.codigo.append(f"print({valor})")
            elif hijos[0]["nodo"] == "if":
                self.generar_if(hijos)
            elif hijos[0]["nodo"] == "while":
                self.generar_while(hijos)
            else:
                self.generar_codigo(hijos[0])  # bloque directo

        elif tipo == "bloque":
            self.generar_codigo(hijos[1])

        elif tipo == "elseParte":
            if hijos and hijos[0]["nodo"] == "else":
                self.generar_codigo(hijos[1])  # hijos[1] es el bloque

        elif tipo == "expr":
            if len(hijos) == 1:
                return self.generar_codigo(hijos[0])
            elif len(hijos) == 3:
                op1 = self.generar_codigo(hijos[0])
                op = hijos[1]["valor"]
                op2 = self.generar_codigo(hijos[2])
                temp = self.nueva_temp()
                self.codigo.append(f"{temp} = {op1} {op} {op2}")
                return temp

        elif tipo == "num":
            return hijos[0]["valor"]

        elif tipo == "id":
            return hijos[0]["valor"]

    def generar_if(self, hijos):
        cond = self.generar_codigo(hijos[2])
        etiqueta_falso = self.nueva_etiqueta()
        etiqueta_fin = self.nueva_etiqueta()

        self.codigo.append(f"ifFalse {cond} goto {etiqueta_falso}")
        self.generar_codigo(hijos[4])
        self.codigo.append(f"goto {etiqueta_fin}")
        self.codigo.append(f"{etiqueta_falso}:")
        self.generar_codigo(hijos[5])
        self.codigo.append(f"{etiqueta_fin}:")

    def generar_while(self, hijos):
        etiqueta_inicio = self.nueva_etiqueta()
        etiqueta_falso = self.nueva_etiqueta()

        self.codigo.append(f"{etiqueta_inicio}:")
        cond = self.generar_codigo(hijos[2])
        self.codigo.append(f"ifFalse {cond} goto {etiqueta_falso}")
        self.generar_codigo(hijos[4])
        self.codigo.append(f"goto {etiqueta_inicio}")
        self.codigo.append(f"{etiqueta_falso}:")
