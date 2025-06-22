def ejecutar_instrucciones(instrucciones):
    variables = {}
    temporales = {}
    etiquetas = {}
    salida = []

    # 🧩 Paso 1: mapear etiquetas (ej. L0:)
    for i, inst in enumerate(instrucciones):
        if inst.endswith(":"):
            etiquetas[inst[:-1]] = i

    i = 0
    while i < len(instrucciones):
        inst = instrucciones[i].strip()

        if inst == "":
            i += 1
            continue

        # 🎯 GOTO directo
        if inst.startswith("goto"):
            destino = inst.split()[1]
            i = etiquetas[destino]
            continue

        # 🔍 IF FALSE condicional
        elif inst.startswith("ifFalse"):
            _, temp, _, destino = inst.split()
            valor = temporales.get(temp, False)
            if not valor:
                i = etiquetas[destino]
            else:
                i += 1
            continue

        # 🏷️ Etiquetas como L0:
        elif inst.endswith(":"):
            i += 1
            continue

        # 🖨️ Imprimir valor
        elif inst.startswith("print("):
            expr = inst[6:-1].strip()  # quitar print(...)
            if expr in variables:
                valor = variables[expr]
            elif expr in temporales:
                valor = temporales[expr]
            else:
                try:
                    valor = eval(expr)
                except:
                    valor = expr
            salida.append(str(valor))
            print(f">>> {valor}")
            i += 1
            continue

        # 🧮 Asignaciones y operaciones
        elif "=" in inst:
            izq, der = inst.split("=", 1)
            izq = izq.strip()
            der = der.strip()

            # Sustituir variables/temporales en la expresión
            for var in sorted(variables, key=len, reverse=True):
                der = der.replace(var, str(variables[var]))
            for temp in sorted(temporales, key=len, reverse=True):
                der = der.replace(temp, str(temporales[temp]))

            try:
                resultado = eval(der)
            except:
                resultado = der  # puede ser un string literal

            if izq.startswith("t"):
                temporales[izq] = resultado
            else:
                variables[izq] = resultado

            i += 1
            continue

        else:
            print(f"⚠️ Instrucción no reconocida: {inst}")
            i += 1

    return salida
