class EvaluadorHoc5:
    def __init__(self, instrucciones):
        self.instrucciones = instrucciones
        self.variables = {}
        self.etiquetas = {}
        self.pc = 0  # contador de programa

    def ejecutar(self):
        # Primera pasada para registrar etiquetas
        for i, instruccion in enumerate(self.instrucciones):
            if instruccion[0] == "label":
                self.etiquetas[instruccion[1]] = i

        # Segunda pasada: ejecución
        self.pc = 0
        while self.pc < len(self.instrucciones):
            instruccion = self.instrucciones[self.pc]
            tipo = instruccion[0]

            if tipo == "asignar":
                var, valor = instruccion[1], self.obtener_valor(instruccion[2])
                self.variables[var] = valor

            elif tipo == "print":
                valor = self.obtener_valor(instruccion[1])
                print(valor)

            elif tipo == "if_false":
                condicion = self.obtener_valor(instruccion[1])
                if not condicion:
                    self.pc = self.etiquetas[instruccion[2]]
                    continue

            elif tipo == "goto":
                self.pc = self.etiquetas[instruccion[1]]
                continue

            elif tipo == "label":
                pass  # ya fueron procesadas antes

            self.pc += 1

    def obtener_valor(self, operando):
        # Operando puede ser variable, número o temporal
        if isinstance(operando, (int, float)):
            return operando
        if operando in self.variables:
            return self.variables[operando]
        try:
            return float(operando)
        except ValueError:
            return 0  # Por defecto si no se reconoce

    def mostrar_variables(self):
        print("\n📦 Variables actuales:")
        for k, v in self.variables.items():
            print(f"{k} = {v}")

from DescensoRecursivo.DescensoFunciones import DescensoFuncionesPostfija

def corregir_tokens_hoc5(tokens, palabras_reservadas):
    constantes = DescensoFuncionesPostfija([]).constantes

    for lex in tokens:
        texto = lex.lexema.strip()
        lower = texto.lower()
        upper = texto.upper()

        # 🟡 Palabras reservadas (if, else, while, print, for, funciones...)
        if lower in palabras_reservadas:
            lex.token = palabras_reservadas[lower]

        # 🟡 Constantes matemáticas (PI, EULER...) se reconocen como 'num' (token 210)
        elif upper in constantes:
            lex.token = 210

        # ⚠️ Si ya fue reconocido correctamente por el AFD, no lo cambies

        # ✅ Si sigue siendo alfabético y no está en reservadas, es id
        elif lex.token == 220 and lower not in palabras_reservadas:
            lex.token = 220

        # ✅ Si es un número entero o decimal mal detectado, lo corregimos a 210
        elif texto.replace('.', '', 1).isdigit():
            lex.token = 210


"""def corregir_tokens_hoc5(tokens, palabras_reservadas):
    constantes = DescensoFuncionesPostfija([]).constantes

    for i, lex in enumerate(tokens):
        texto = lex.lexema.strip()
        lower = texto.lower()
        upper = texto.upper()

        # Palabras reservadas como if, else, while, print
        if lower in palabras_reservadas:
            lex.token = palabras_reservadas[lower]

        # Constantes como PI, EULER, etc.
        elif upper in constantes:
            lex.token = 190  # num

        # Variables o identificadores
        elif lex.token == 220:
            lex.token = 220

        # Números
        elif texto.isdigit():
            lex.token = 190"""
