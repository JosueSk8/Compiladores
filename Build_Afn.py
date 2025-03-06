from Estados import Estado
from Transicion import Transicion
from AFN import AFN

#Backend
#Crear un AFn Basico
def crear_Afn(simbolo):
    q0 = Estado()
    q1 = Estado(es_aceptacion=True)

    return AFN(q0, q1,[Transicion(q0,simbolo,q1)])

#Unir 2 afns
def union_afn(afn1, afn2):
    """Construye el AFN resultante de la unión (a | b)."""
    nuevo_inicial = Estado()  # Nuevo estado inicial
    nuevo_final = Estado(es_aceptacion=True)  # Nuevo estado de aceptación

    # Transiciones epsilon (ε) del nuevo inicial a los iniciales de AFN1 y AFN2
    transiciones = [
        Transicion(nuevo_inicial, 'ε', afn1.estado_inicial),
        Transicion(nuevo_inicial, 'ε', afn2.estado_inicial),
        Transicion(afn1.estado_aceptacion,'ε', nuevo_final),
        Transicion(afn2.estado_aceptacion, 'ε', nuevo_final)
    ]

    # Mantener las transiciones de ambos AFNs
    transiciones.extend(afn1.transiciones)
    transiciones.extend(afn2.transiciones)

    # Transiciones epsilon (ε) de los estados de aceptación al nuevo final
    #transiciones.append(Transicion(afn1.estado_aceptacion, 'ε', nuevo_final))
    #transiciones.append(Transicion(afn2.estado_aceptacion, 'ε', nuevo_final))

    # Desactivar los estados de aceptación antiguos
    afn1.estado_aceptacion.es_aceptacion = False
    afn2.estado_aceptacion.es_aceptacion = False

    return AFN(nuevo_inicial, nuevo_final, transiciones)

#Cerradura *
def cierre_kleene(afn):
    nuevo_inicial = Estado()  # Nuevo estado inicial
    nuevo_final = Estado(es_aceptacion=True)  # Nuevo estado de aceptación

    transiciones = [
        Transicion(nuevo_inicial, 'ε', afn.estado_inicial),  # ε -> antiguo inicial
        Transicion(nuevo_inicial, 'ε', nuevo_final),         # ε -> nuevo final
        Transicion(afn.estado_aceptacion, 'ε', afn.estado_inicial),  # Loop (repetición)
        Transicion(afn.estado_aceptacion, 'ε', nuevo_final)  # ε -> nuevo final
    ]

    # Mantener las transiciones del AFN original
    transiciones.extend(afn.transiciones)

    # Desactivar el estado de aceptación anterior
    afn.estado_aceptacion.es_aceptacion = False

    return AFN(nuevo_inicial, nuevo_final, transiciones)

#Opcional ?
def operador_integorracion(afn):
    """Construye el AFN resultante de la operación de cierre opcional (a? o (a|b)?)."""
    nuevo_inicial = Estado()  # Nuevo estado inicial
    nuevo_final = Estado(es_aceptacion=True)  # Nuevo estado de aceptación

    transiciones = [
        # Transición ε desde el nuevo estado inicial al estado final (aceptar cadena vacía)
        Transicion(nuevo_inicial, 'ε', nuevo_final),

        # Transición ε desde el nuevo estado inicial al estado inicial del AFN original
        Transicion(nuevo_inicial, 'ε', afn.estado_inicial),

        # Transición ε desde el estado de aceptación del AFN original al nuevo estado de aceptación
        Transicion(afn.estado_aceptacion, 'ε', nuevo_final),
    ]

    # Agregar todas las transiciones del AFN original
    transiciones.extend(afn.transiciones)

    # Desactivar el estado de aceptación anterior
    afn.estado_aceptacion.es_aceptacion = False

    # Crear el nuevo AFN con las transiciones agregadas
    return AFN(nuevo_inicial, nuevo_final, transiciones)#op

#Cerradura +
def operador_mas(afn):
    """Construye el AFN resultante de la operación de cierre `e+`."""
    # Crear un nuevo estado inicial
    nuevo_inicial = Estado()

    # Crear un nuevo estado de aceptación
    nuevo_final = Estado(es_aceptacion=True)

    # Transiciones para el nuevo AFN
    transiciones = [
        # ε-transición desde el nuevo estado inicial al estado inicial de afn
        Transicion(nuevo_inicial, 'ε', afn.estado_inicial),

        # ε-transición desde el estado de aceptación de afn al nuevo estado de aceptación
        Transicion(afn.estado_aceptacion, 'ε', nuevo_final),

        # ε-transición desde el estado de aceptación de afn al estado inicial de afn
        Transicion(afn.estado_aceptacion, 'ε', afn.estado_inicial)
    ]

    # Agregar todas las transiciones del AFN original
    transiciones.extend(afn.transiciones)

    # Desactivar el estado de aceptación del AFN original
    afn.estado_aceptacion.es_aceptacion = False

    # Crear el nuevo AFN que representa `e+`
    return AFN(nuevo_inicial, nuevo_final, transiciones)

#Concatenar 2 afns
def operador_concatenacion(afn1, afn2):
    """Construye el AFN resultante de la operación de concatenación `e1°e2`."""
    # Crear un nuevo estado inicial
    nuevo_inicial = Estado()

    # Crear un nuevo estado de aceptación
    nuevo_final = Estado(es_aceptacion=True)

    # Transiciones para el nuevo AFN
    transiciones = [
        # ε-transición desde el nuevo estado inicial al estado inicial de afn1
        Transicion(nuevo_inicial, 'ε', afn1.estado_inicial),

        # ε-transición desde el estado de aceptación de afn1 al estado inicial de afn2
        Transicion(afn1.estado_aceptacion, 'ε', afn2.estado_inicial),

        # ε-transición desde el estado final de afn2 al nuevo estado de aceptación
        Transicion(afn2.estado_aceptacion, 'ε', nuevo_final)
    ]

    # Agregar las transiciones de afn1 y afn2
    transiciones.extend(afn1.transiciones)
    transiciones.extend(afn2.transiciones)

    # Desactivar los estados de aceptación de los AFNs originales
    afn1.estado_aceptacion.es_aceptacion = False
    afn2.estado_aceptacion.es_aceptacion = False

    # Crear el nuevo AFN que representa la concatenación de e1°e2
    return AFN(nuevo_inicial, nuevo_final, transiciones)







