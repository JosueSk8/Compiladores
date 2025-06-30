
from DescensoRecursivo.DescensoFunciones import DescensoFuncionesPostfija

def corregir_tokens_hoc5(tokens, palabras_reservadas):
    constantes = DescensoFuncionesPostfija([]).constantes

    # Elimina tabulaciones
    tokens[:] = [t for t in tokens if t.token != 240]

    for lex in tokens:
        texto = lex.lexema.strip()
        lower = texto.lower()
        upper = texto.upper()

        # Palabras reservadas y funciones
        if lower in palabras_reservadas:
            lex.token = palabras_reservadas[lower]
            lex.lexema = lower  # Asegura que el parser reciba 'sin', 'cos', etc.

        # Constantes matemáticas como PI, EULER, etc.
        elif upper in constantes:
            lex.token = 210  # num
            lex.lexema = str(constantes[upper])

        # Revalidación de identificadores
        elif lex.token == 220 and lower not in palabras_reservadas:
            lex.token = 220

        # Corrección para números mal tipificados
        elif texto.replace('.', '', 1).isdigit():
            lex.token = 210



class EvaluadorHoc5:
    def __init__(self, instrucciones):
        self.instrucciones = instrucciones
        self.variables = {}
        self.etiquetas = {}
        self.pc = 0

    def ejecutar(self):
        # Registrar etiquetas
        for i, instruccion in enumerate(self.instrucciones):
            if instruccion[0] == "label":
                self.etiquetas[instruccion[1]] = i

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
                pass

            self.pc += 1

    def obtener_valor(self, operando):
        if isinstance(operando, (int, float)):
            return operando
        if operando in self.variables:
            return self.variables[operando]
        try:
            return float(operando)
        except ValueError:
            return 0

    def mostrar_variables(self):
        print("\n\U0001F4E6 Variables actuales:")
        for k, v in self.variables.items():
            print(f"{k} = {v}")
