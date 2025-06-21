from graphviz import Digraph
import itertools
from AFDS_AFNS.Estados import Estado
from AFDS_AFNS.Transicion import Transicion
import json



class AFD:
    contador = 1
    def __init__(self, AFN =None):
        self.id = f"AFD {AFD.contador}"
        AFD.contador += 1
        self.AFN = AFN
        self.estados_AFD = {}  # Clave: conjunto de estados del AFN, Valor: nuevo estado del AFD
        self.transiciones_AFD = []  # Lista de transiciones en el AFD
        self.nombres_estados_AFD = {}  # Asignamos nombres únicos (A, B, C...) a los estados del AFD
        self.estado_inicial = None
        self.estados_aceptacion = set()
        self.nombre_generador = self.generar_nombres()  # Generador de nombres de estado
        self.expresion = AFN.expresion_regular()
        self.alfabeto = {simbolo for simbolo in AFN.alfabeto if simbolo != "ε"}
        self.construir_AFD()
        self.cargado_desde_json = AFN is None  # True si es desde JSON, False si es desde un AFN


        self.estados = set(self.estados_AFD.values())

    def __str__(self):
        resultado = f"\n\nAFD: {self.id}\n"

        # Estado inicial
        if self.estado_inicial:
            resultado += f"\nEstado Inicial: {self.estado_inicial.nombre} (Token: {self.estado_inicial.getToken()})\n"
        else:
            resultado += "\nEstado Inicial: None\n"

        # Estados de aceptación con token
        resultado += "\nEstados de Aceptación:\n\n"
        for estado in self.estados:
            if estado.es_aceptacion:
                resultado += f"{estado.nombre} (Token: {estado.getToken()})\n"

        # Alfabeto
        resultado += f"\nAlfabeto: Σ = {self.alfabeto}\n"

        # Recoger solo los símbolos que llevan a estados de aceptación con token
        simbolo_token = {}
        for transicion in self.transiciones_AFD:
            destino = transicion.destino
            if destino.es_aceptacion and destino.getToken() != -1:
                simbolo = transicion.simbolo
                token = destino.getToken()
                if simbolo not in simbolo_token:
                    simbolo_token[simbolo] = token

        # Ordenar por token de menor a mayor
        simbolos_ordenados = sorted(simbolo_token.items(), key=lambda item: item[1])

        # Mostrar la tabla de símbolos y tokens
        resultado += "\nSímbolos y Tokens :\n\n"
        for simbolo, token in simbolos_ordenados:
            resultado += f"  '{simbolo}' → Token: {token}\n"

        # Expresión regular
        resultado += f"\nExpresión Regular: {self.expresion}\n"

        # Transiciones
        resultado += "\nTransiciones:\n\n"
        for t in self.transiciones_AFD:
            resultado += f"{t}\n"

        return resultado

    

    def to_dict(self):
        return {
            "id": self.id,
            "estados": [
                {"nombre": estado.nombre, "token": estado.getToken()} for estado in self.estados
            ],
            "alfabeto": list(self.alfabeto),
            "estado_inicial": self.estado_inicial.nombre,
            "estados_aceptacion": [estado.nombre for estado in self.estados_aceptacion],
            "transiciones": [
                {
                    "origen": trans.origen.nombre,
                    "simbolo": trans.simbolo,
                    "destino": trans.destino.nombre
                }
                for trans in self.transiciones_AFD
            ],
            "expresion": self.expresion
        }

    @classmethod
    def from_json(cls, data):
        afd = cls.__new__(cls)  # Crear instancia vacía

        # Inicializar atributos manualmente
        afd.id = data["id"]
        afd.alfabeto = set(data["alfabeto"])
        afd.expresion = data["expresion"]
        afd.estados = set()
        afd.transiciones_AFD = []
        afd.estados_AFD = {}
        afd.nombres_estados_AFD = {}
        afd.nombre_generador = afd.generar_nombres()
        afd.cargado_desde_json = True  # Indicar que viene de JSON

        afd.estados_aceptacion = set()



        # Crear estados
        nombre_a_estado = {}
        for estado_data in data["estados"]:

            # Verificar si `estado_data` es un diccionario
            if isinstance(estado_data, dict):
                nombre = estado_data["nombre"]
                token = estado_data["token"]  # Obtener el token del estado
                es_aceptacion = nombre in data["estados_aceptacion"]
                estado = Estado(es_aceptacion, nombre=nombre)
                estado.setToken(token)  # Asignar el token al estado

                afd.estados.add(estado)
                nombre_a_estado[nombre] = estado

                if es_aceptacion:
                    afd.estados_aceptacion.add(estado)
            else:
                print("Error: Estado no es un diccionario. Datos incorrectos.")
                return None

        # Crear transiciones
        for transicion in data["transiciones"]:
            origen = nombre_a_estado[transicion["origen"]]
            destino = nombre_a_estado[transicion["destino"]]
            simbolo = transicion["simbolo"]
            afd.transiciones_AFD.append(Transicion(origen, simbolo, destino))

        afd.estado_inicial = nombre_a_estado[data["estado_inicial"]]

        return afd

    def guardar_json(self, filename="afd.json"):
        """ Guarda el AFD en un archivo JSON """
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=4)
        print(f"AFD guardado en {filename}")

    @classmethod
    def cargar_desde_json(cls, filename="afd.json"):
        """ Carga un AFD desde un archivo JSON """
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        return cls.from_json(data)

    def construir_AFD(self):
        """ Algoritmo de subconjuntos para construir el AFD """
        estados_pendientes = []
        estado_inicial_clausura = frozenset(self.epsilon_clausura({self.AFN.estado_inicial}))
        nuevo_estado = Estado(es_aceptacion=self.verificar_aceptacion(estado_inicial_clausura))

        nombre_estado = next(self.nombre_generador)
        self.estados_AFD[estado_inicial_clausura] = nuevo_estado
        self.nombres_estados_AFD[estado_inicial_clausura] = nombre_estado
        nuevo_estado.nombre = nombre_estado

        self.estado_inicial = nuevo_estado
        estados_pendientes.append(estado_inicial_clausura)

        # Obtener el token de los estados de aceptación si lo tienen
        if nuevo_estado.es_aceptacion:
            nuevo_estado_token = nuevo_estado.getToken()  # Obtener token del estado
            print(f"Token del estado {nuevo_estado.nombre}: {nuevo_estado_token}")

        while estados_pendientes:
            conjunto_actual = estados_pendientes.pop(0)
            estado_actual = self.estados_AFD[conjunto_actual]

            for simbolo in self.alfabeto:
                alcanzables = self.mover(conjunto_actual, simbolo)
                nueva_clausura = frozenset(self.epsilon_clausura(alcanzables))

                if not nueva_clausura:
                    continue

                if nueva_clausura not in self.estados_AFD:
                    nuevo_nombre = next(self.nombre_generador)
                    nuevo_estado = Estado(es_aceptacion=self.verificar_aceptacion(nueva_clausura))
                    nuevo_estado.nombre = nuevo_nombre

                    # Obtener el token de los nuevos estados de aceptación si lo tienen
                    if nuevo_estado.es_aceptacion:
                        nuevo_estado_token = nuevo_estado.getToken()  # Obtener token del estado
                        print(f"Token del estado {nuevo_estado.nombre}: {nuevo_estado_token}")

                    self.estados_AFD[nueva_clausura] = nuevo_estado
                    self.nombres_estados_AFD[nueva_clausura] = nuevo_nombre
                    estados_pendientes.append(nueva_clausura)

                estado_destino = self.estados_AFD[nueva_clausura]
                self.transiciones_AFD.append(Transicion(estado_actual, simbolo, estado_destino))

    def getID(self):
        return self.id

    def construir_AFD(self):
        """ Algoritmo de subconjuntos para construir el AFD """
        estados_pendientes = []  # Estados por procesar

        #  Estado inicial del AFD = ε-clausura del estado inicial del AFN
        estado_inicial_clausura = frozenset(self.epsilon_clausura({self.AFN.estado_inicial}))

        # Crear nuevo estado
        nuevo_estado = Estado(es_aceptacion=self.verificar_aceptacion(estado_inicial_clausura))

        # Asignar el token al nuevo estado
        nuevo_estado.setToken(self.obtener_token_conjunto(estado_inicial_clausura))  # Asignar token
        nombre_estado = next(self.nombre_generador)  # Obtener el primer nombre A B C D E .....
        self.estados_AFD[estado_inicial_clausura] = nuevo_estado
        self.nombres_estados_AFD[estado_inicial_clausura] = nombre_estado
        nuevo_estado.nombre = nombre_estado  # Asignar nombre

        self.estado_inicial = nuevo_estado
        estados_pendientes.append(estado_inicial_clausura)

        # Procesamos cada conjunto de estados
        while estados_pendientes:
            conjunto_actual = estados_pendientes.pop(0)
            estado_actual = self.estados_AFD[conjunto_actual]

            for simbolo in self.AFN.alfabeto:
                if simbolo == "ε":
                    continue  # No procesamos epsilon

                #  Mover y clausura
                alcanzables = self.mover(conjunto_actual, simbolo)
                nueva_clausura = frozenset(self.epsilon_clausura(alcanzables))

                if not nueva_clausura:
                    continue  # No hay transición válida

                # Si el estado no existe en el AFD, lo creamos
                if nueva_clausura not in self.estados_AFD:
                    nuevo_nombre = next(self.nombre_generador)
                    nuevo_estado = Estado(es_aceptacion=self.verificar_aceptacion(nueva_clausura))

                    # Asignar token al nuevo estado
                    nuevo_estado.setToken(self.obtener_token_conjunto(nueva_clausura))
                    nuevo_estado.nombre = nuevo_nombre  # Asignar nombre

                    self.estados_AFD[nueva_clausura] = nuevo_estado
                    self.nombres_estados_AFD[nueva_clausura] = nuevo_nombre
                    estados_pendientes.append(nueva_clausura)

                # Agregar la transición
                estado_destino = self.estados_AFD[nueva_clausura]
                self.transiciones_AFD.append(Transicion(estado_actual, simbolo, estado_destino))

    def obtener_token_conjunto(self, conjunto_estados):
        """Retorna el token del conjunto si hay algún estado de aceptación con token válido."""
        for estado in conjunto_estados:
            if estado.es_aceptacion and estado.getToken() != -1:
                return estado.getToken()
        return -1

    def epsilon_clausura(self, conjunto_estados):
        """ Devuelve la ε-clausura de un conjunto de estados """
        clausura = set(conjunto_estados)
        stack = list(conjunto_estados)

        while stack:
            estado = stack.pop()
            for transicion in self.AFN.transiciones:
                if transicion.origen == estado and transicion.simbolo == "ε":
                    if transicion.destino not in clausura:
                        clausura.add(transicion.destino)
                        stack.append(transicion.destino)

        return clausura

    def mover(self, conjunto_estados, simbolo):
        """ Devuelve el conjunto de estados alcanzables con un símbolo """
        resultado = set()
        for estado in conjunto_estados:
            for transicion in self.AFN.transiciones:
                if transicion.origen == estado and transicion.simbolo == simbolo:
                    resultado.add(transicion.destino)
        return resultado

    def verificar_aceptacion(self, conjunto_estados):
        """ Si cualquier estado en el conjunto es de aceptación, todo el conjunto lo es """
        return any(estado.es_aceptacion for estado in conjunto_estados)

    def generar_nombres(self):
        """ Generador de nombres A, B, C... Z, AA, AB... """
        for longitud in range(1, 3):  # Hasta 2 letras
            for letras in itertools.product("ABCDEFGHIJKLMNOPQRSTUVWXYZ", repeat=longitud):
                yield "".join(letras)

    def imprimir_tabla_transiciones(self):
        """ Imprime la tabla de transiciones del AFD junto con las clausuras ε de los estados del AFN """

        # Imprimir las ε-clausuras de los estados del AFN
        print("\nε-Clausuras de los estados del AFN:")
        print("=" * 50)
        for estado in self.AFN.estados:
            clausura = self.epsilon_clausura({estado})  # Obtener clausura ε del estado
            clausura_str = "{" + ", ".join(e.nombre for e in clausura) + "}"
            print(f"ε-Clausura({estado.nombre}): {clausura_str}")
        print("=" * 50)

        # Imprimir la tabla de transiciones del AFD
        print("\nTabla de Transiciones del AFD:")
        print(f"{'Estado':<10} {'Símbolo':<10} {'Nuevo Estado'}")
        print("=" * 40)

        for transicion in self.transiciones_AFD:
            print(f"{transicion.origen.nombre:<10} {transicion.simbolo:<10} {transicion.destino.nombre}")

        print("=" * 40)

    def procesar_cadena(self, cadena):
        """ Procesa una cadena en el AFD y devuelve True si es aceptada, False en caso contrario """
        estado_actual = self.estado_inicial  # Iniciar en el estado inicial

        for simbolo in cadena:
            transicion_valida = None

            # Buscar la transición correspondiente al símbolo
            for transicion in self.transiciones_AFD:
                if transicion.origen == estado_actual and transicion.simbolo == simbolo:
                    transicion_valida = transicion
                    break

            if transicion_valida:
                estado_actual = transicion_valida.destino  # Avanzar al siguiente estado
            else:
                return False  # No hay transición válida, la cadena es rechazada

        return estado_actual.es_aceptacion  # Devuelve True si terminó en estado de aceptación

    def generar_diagrama_1(self, filename="afd"):
        dot = Digraph(format="pdf")
        dot.attr(rankdir="LR")

        dot.node("", shape="point")
        dot.edge("", self.estado_inicial.nombre)

        for conjunto, estado in self.estados_AFD.items():
            forma = "doublecircle" if estado.es_aceptacion else "circle"
            dot.node(estado.nombre, shape=forma)

        for transicion in self.transiciones_AFD:
            simbolo = self._escapar_simbolo_graphviz(transicion.simbolo)
            dot.edge(transicion.origen.nombre, transicion.destino.nombre, label=simbolo)

        dot.render(filename, view=True)

    def _escapar_simbolo_graphviz(self, simbolo):
        if simbolo is None:
            return ""
        simbolo = str(simbolo)
        simbolo = simbolo.replace("\\", r"\\")  # Escapa la barra invertida
        simbolo = simbolo.replace("\n", r"\\n")  # Escapa salto de línea
        simbolo = simbolo.replace("\"", r"\\\"")  # Escapa comillas
        return simbolo

    def generar_diagrama_2(self, filename="afd"):
        dot = Digraph(format="pdf")
        dot.attr(rankdir="LR")

        dot.node("", shape="point")
        dot.edge("", self.estado_inicial.nombre)

        for estado in self.estados:
            forma = "doublecircle" if estado in self.estados_aceptacion else "circle"
            dot.node(estado.nombre, shape=forma)

        for transicion in self.transiciones_AFD:
            simbolo = self._escapar_simbolo_graphviz(transicion.simbolo)
            dot.edge(transicion.origen.nombre, transicion.destino.nombre, label=simbolo)

        dot.render(filename, view=True)

    def generar_diagrama(self, filename="afd"):
        """ Genera el diagrama correcto según el origen del AFD """
        if self.cargado_desde_json:
            self.generar_diagrama_2(filename)
        else:
            self.generar_diagrama_1(filename)
