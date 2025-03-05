
from Build_Afn import *

AFNS = []

def menu():

    texto = """
        [1] Crear AFN Basico
        [2] Unir 2 AFN's
        [3] Concatenar 2 AFN´s
        [4] Cerradura de un AFN
        [5] Cerradura * de un AFN
        [6] Operador ?
        [7] Salir """

    while True:
        print(texto)
        opcion = int(input("Seleccione una opcion: "))

        match opcion:
            case 1:
                simbolo = input("Digite el simbolo de transicion: ")
                AFNS.append(simbolo[0])
                print("se Creo el  creado con exito")
            case 2:
                pass
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 7:
                print("Fin del programa")
                break


# **Construcción de los AFNs básicos para "a" y "b"**
#AFN A
afn_a = crear_Afn("a")
#AFN B
afn_b = crear_Afn("b")

#afn_a.generar_diagrama()
#afn_b.generar_diagrama("b")

# **Construcción del AFN resultante de (a | b)**
afn_union = union_afn(afn_a, afn_b)
#afn_union.generar_diagrama("afn_union")

# Contruccion del cierre de kleeen a+
kleen = cierre_kleene(afn_a)
#kleen.generar_diagrama("kleen")

# **Ejemplo de uso del operador ?**
afn_pregunta = operador_integorracion(afn_a)
#afn_pregunta.generar_diagrama("afn_pregunta")


# **Ejemplo de uso del operador `e+`**
afn_plus = operador_mas(afn_a)  # Aplicar el operador `e+` al autómata `afn_a`
#afn_plus.generar_diagrama("afn_plus")

# **Ejemplo de uso del operador de concatenación**
afn_concatenado = operador_concatenacion(afn_a, afn_b)
#afn_concatenado.generar_diagrama("afn_concatenado")


menu()