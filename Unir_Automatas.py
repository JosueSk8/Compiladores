#from Menu_Thomson import AFNS
from Menu_Thomson import verificarLongitud
from Menu_Thomson import getAFN
from Menu_Thomson import AFNS
from Estados import Estado
from Transicion import Transicion
from AFN import * 
from os import system

def seleccionarAutomatas():  # Me devuelve la lista de los autómatas que seleccione
    if verificarLongitud(2, AFNS):
        
        automatasSeleccionados = []
        dic = {'yes': 1, 'no': 0}

        while True:
            # Verifica si aún hay autómatas disponibles
            if not AFNS:
                system("color D")
                print("\n\tYa no hay automatas disponibles.\n")
                break

            automata = getAFN(AFNS)
            automatasSeleccionados.append(automata)

            print(f"\n\tAutomata seleccionado.\n\n{automata}")

            while True:  # Bucle interno para manejar la excepción KeyError
                system("color d")
                opcion = input("\nDeseas agregar otro automata? yes/no\n\n>> ").strip().lower()

                try:
                    if dic[opcion]:
                        # Si el usuario dice "yes" pero ya no hay más autómatas
                        if not AFNS:
                            print("\n\tYa no hay más automatas para seleccionar.\n")
                            system("pause")
                            system("cls")
                            return automatasSeleccionados

                        print("\n\tSeleccione otro automata ")
                        break  # Sale del bucle interno para pedir otro autómata
                    else:
                        print(f"\n\tAutomatas Seleccionados: {len(automatasSeleccionados)}")
                        for automata in automatasSeleccionados:
                            print(automata, end=" ")
                        return automatasSeleccionados  # Retorna la lista final
                except KeyError:
                    system("color 4")  # Cambia color a rojo para resaltar el error
                    print("\n\tOpcion invalida. Escribe 'yes' o 'no'.\n")
                    system("pause")
                    system("cls")

    else: 
        system("color 4")
        print("\t\nCrea por lo menos 2 AFNS para poder usar esta opcion")
        system("pause")
        system("cls")
        return []
    

def generarTokens():
    token = 10
    while True:
        yield token
        token += 10

def asignarTokens(lista_afns):
    """Asigna tokens únicos a los estados de aceptación en la lista de AFNs."""
    token_gen = generarTokens()  # Generador único para tokens

    for afn in lista_afns:  # Recorremos todos los AFNs seleccionados
        for estado in afn.estados:
            if estado.es_aceptacion: 
                estado.setToken(next(token_gen))  # Asigna token único a estados de aceptación
            else:
                estado.setToken(-1)  # Asegúrate de que los no aceptantes tienen -1

        # Muestra los estados con sus tokens asignados (para depuración)
        print(f"\nAutomata: {afn.id}")
        for estado in afn.estados:
            print(f"Estado: {repr(estado)} -> Token: {estado.token}")



def unirAutomatas():
    """Une varios AFNs mediante un nuevo estado inicial con transiciones epsilon, evitando transiciones duplicadas."""
    
    afns = seleccionarAutomatas()

    if afns != []:
        # Crear el nuevo estado inicial
        nuevo_inicial = Estado()
        asignarTokens(afns)

        # Crear transiciones epsilon hacia cada AFN
        transiciones = [Transicion(nuevo_inicial, 'ε', afn.estado_inicial) for afn in afns]

        # Usar sets para evitar duplicados
        todos_estados = set()
        todas_transiciones = set()

        for afn in afns:
            todos_estados.update(afn.estados)
            todas_transiciones.update(afn.transiciones)

        # Agregar el nuevo estado inicial y las transiciones epsilon
        todos_estados.add(nuevo_inicial)
        todas_transiciones.update(transiciones)

        # Eliminar transiciones duplicadas: (origen, símbolo, destino) debe ser único
        transiciones_unicas = set()
        for t in todas_transiciones:
            transiciones_unicas.add((t.origen, t.simbolo, t.destino))

        # Crear las transiciones únicas nuevamente
        transiciones_final = [Transicion(orig, sym, dest) for orig, sym, dest in transiciones_unicas]

        # Crear un nuevo AFN unificado
        afn_unificado = AFN(
            nuevo_inicial,
            None,  # Sin estado único de aceptación inicial por ahora
            transiciones_final
        )

        # Añadir estados y alfabeto sin duplicar
        afn_unificado.estados = list(todos_estados)

        # Unir el alfabeto de todos los AFNs
        for afn in afns:
            afn_unificado.alfabeto.update(afn.alfabeto)

        # Asignar un estado de aceptación al nuevo AFN unificado
        # Por ejemplo, podemos tomar el último estado de aceptación de uno de los AFNs o crear uno nuevo
        afn_unificado.estado_aceptacion = Estado()  # Crea un nuevo estado de aceptación o elige uno existente

        return afn_unificado
    
    else:
        return None

       
    
    
    