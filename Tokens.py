
def generarTokens(): #funcion generadora para tokens
    token = 10
    while True:
        yield token
        token += 10

def asignarTokens(lista_afns): #funcion para asignar tokens a los estados de aceptacion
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
