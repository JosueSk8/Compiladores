#from Menu_Thomson import AFNS
from Menus.Menu_Thomson import verificarLongitud
from Menus.Menu_Thomson import getAFN
from Menus.Menu_Thomson import AFNS
from AFDS_AFNS.Estados import Estado
from AFDS_AFNS.Transicion import Transicion
from AFDS_AFNS.AFN import *
from Utilidades.Tokens import asignarTokens
from os import system

def seleccionarAutomatas():
    """
    Permite seleccionar múltiples AFNs desde la lista AFNS.
    Si se cancela (con Enter), se devuelven los AFNs previamente seleccionados a la lista original.
    Retorna una lista de AFNs seleccionados o None si se cancela.
    """
    if verificarLongitud(1, AFNS):
        automatasSeleccionados = []

        while True:
            if not AFNS:
                system("color D")
                print("\n\tYa no hay más autómatas disponibles.\n")
                break

            print("\nPresiona Enter paracancelar la selección.")
            automata = getAFN(AFNS)
            if automata is None:
                # Cancelación: revertimos los autómatas seleccionados
                AFNS.extend(automatasSeleccionados)
                system("color 4")
                print("\n\tSelección cancelada. Se restauraron los autómatas a la lista original.\n")
    
                return None

            automatasSeleccionados.append(automata)
            print(f"\n\tAutómata seleccionado:\n{automata}")

            if not AFNS:
                system("color 5")
                print("\n\tYa no hay más autómatas para seleccionar.\n")
                break

            opcion = input("\n¿Deseas agregar otro autómata? (yes/no o Enter para cancelar)\n\n>> ").strip().lower()
            if opcion == "":
                # Cancelación: revertimos todos los seleccionados
                AFNS.extend(automatasSeleccionados)
                system("color 4")
                print("\n\tSelección cancelada. Se restauraron los autómatas a la lista original.\n")
                system("pause")
                system("cls")
                return None
            elif opcion == "yes":
                continue
            elif opcion == "no":
                break
            else:
                system("color 4")
                print("\n\tOpción inválida. Escribe 'yes', 'no' o presiona Enter para cancelar.")
                system("pause")
                system("cls")

        return automatasSeleccionados if automatasSeleccionados else None

    else:
        system("color 4")
        print("\n\tCrea por lo menos un AFN para poder usar esta opción\n")
        system("pause")
        system("cls")
        return None



def unirAutomatas():
    """
    Une varios AFNs en uno solo, creando un nuevo estado inicial con transiciones epsilon.
    No hace nada si el usuario cancela la selección.
    """
    afns = seleccionarAutomatas()

    if afns is None:
        print("\n\tOperación cancelada. No se creó ningún autómata.\n")
        return None

    # Crear el nuevo estado inicial
    nuevo_inicial = Estado()
    asignarTokens(afns)

    transiciones = [Transicion(nuevo_inicial, 'ε', afn.estado_inicial) for afn in afns]

    todos_estados = set()
    todas_transiciones = set()

    for afn in afns:
        todos_estados.update(afn.estados)
        todas_transiciones.update(afn.transiciones)

    todos_estados.add(nuevo_inicial)
    todas_transiciones.update(transiciones)

    transiciones_unicas = {(t.origen, t.simbolo, t.destino) for t in todas_transiciones}
    transiciones_final = [Transicion(orig, sym, dest) for orig, sym, dest in transiciones_unicas]

    afn_unificado = AFN(nuevo_inicial, None, transiciones_final)
    afn_unificado.estados = list(todos_estados)

    for afn in afns:
        afn_unificado.alfabeto.update(afn.alfabeto)

    afn_unificado.estado_aceptacion = Estado()

    return afn_unificado
