from os import system
import json
from Almacen.almacen import cargar_afds,cargar_gramaticas



title = """
\033[38;5;208m ██████╗ \033[38;5;196m ██████╗  \033[38;5;226m ██████╗██╗ ██████╗ ███╗   ██╗███████╗███████╗
\033[38;5;208m██╔═══██╗\033[38;5;196m██╔══██╗ \033[38;5;226m██╔════╝██║██╔═══██╗████╗  ██║██╔════╝██╔════╝
\033[38;5;208m██║   ██║\033[38;5;196m██████╔╝ \033[38;5;226m██║     ██║██║   ██║██╔██╗ ██║█████╗  ███████╗
\033[38;5;208m██║   ██║\033[38;5;196m██╔═══╝  \033[38;5;226m██║     ██║██║   ██║██║╚██╗██║██╔══╝  ╚════██║
\033[38;5;208m╚██████╔╝\033[38;5;196m██║      \033[38;5;226m╚██████╗██║╚██████╔╝██║ ╚████║███████╗███████║
\033[38;5;208m ╚═════╝ \033[38;5;196m╚═╝       \033[38;5;226m╚═════╝╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝
                                         \033[38;5;196m<\033[38;5;208mJosue_Sk8\033[38;5;196m>\n
\033[38;5;196m{--------------------------------------------------------------------}
         \033[38;5;208m{-------------\033[97mBorrar | Editar\033[38;5;208m-----------------}
\033[38;5;196m{--------------------------------------------------------------------}
"""


menu_opciones = """
    \033[38;5;226m
    [\033[97m1\033[38;5;226m] \033[97mBorrar un AFD o Gramática
    \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mEditar ID del AFD o Gramática
    \033[38;5;226m[\033[97m3\033[38;5;226m] \033[97mRestablecer todo
    \033[38;5;226m[\033[97m4\033[38;5;226m] \033[97mVolver al menú principal
    \033[0m"""



def menuOpciones():
         while True:
            system("color 2")
            print(title)
            print(menu_opciones)

            try:
                opcion = int(input(">> "))
            except ValueError:
                system("color 4")
                print("\n\tError, introduce una opción correcta\n")
                system("pause")
                system("cls")
                continue

            match opcion:
                case 1:
                    system("cls")
                    Borrar_AFD_Gramatica()
                case 2:
                    system("cls")
                    Editar_AFD_Gramatica()
                case 3:
                    system("cls")
                    limpiar_archivos()
                case 4:
                    system("cls")
                    break
                case _:
                    system("color 4")
                    print("\n\tOpción no válida\n")
                    system("pause")
                    system("cls")




texto = """
        \033[38;5;226m[\033[97m1\033[38;5;226m] \033[97mAutomata Finito Determinista
        \033[38;5;226m[\033[97m2\033[38;5;226m] \033[97mGramatica
        \033[38;5;226m[\033[97m3\033[38;5;226m] \033[97mRegresar
    
    """


pregunta1 = "\033[38;5;196m¿\033[97mQue desea Borrar\033[38;5;196m?"
pregunta2 = "\033[38;5;196m¿\033[97mQue desea Editar\033[38;5;196m?"



def Borrar_AFD_Gramatica():
        while True:
            print(f"\n\t{pregunta1}\n\n")
            print(texto)


            try:
                opcion = int(input(">> "))
            except ValueError:
                system("color 4")
                print("\n\tError, introduce una opción correcta\n")
                system("pause")
                system("cls")
                continue

            match opcion:
                case 1:
                    eliminar_afd_por_id()
                case 2:
                    eliminar_gramatica_por_id()
                case 3:
                    system("cls")
                    break
                case _:
                    system("color 4")
                    print("\n\tOpción no válida\n")
                    system("pause")
                    system("cls")

def Editar_AFD_Gramatica():
        while True:
            print(f"\n\t{pregunta2}\n\n")
            print(texto)

            try:
                opcion = int(input(">> "))
            except ValueError:
                system("color 4")
                print("\n\tError, introduce una opción correcta\n")
                system("pause")
                system("cls")
                continue

            match opcion:
                case 1:
                    editar_id_afd()
                case 2:
                    editar_id_gramatica()
                case 3:
                    system("cls")
                    break
                case _:
                    system("color 4")
                    print("\n\tOpción no válida\n")
                    system("pause")
                    system("cls")



def eliminar_afd_por_id(archivo="Almacen/AFDS.json"):
        AFDS = cargar_afds("Almacen/AFDS.json")
        if not AFDS:
            system("color 4")
            print("\tNo hay AFDs para eliminar.")
            system("pause")
            system("cls")
            return

        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)

        while True:
            system("color 2")
            print("\nAFDs disponibles:\n")
            for i, afd in enumerate(datos):
                print(f"\t[{i}] .- ID: {afd['id']}")

            entrada = input("\n>> Seleccione el número a eliminar (Enter para cancelar): ").strip()

            if entrada == "":
                system("color 4")
                print("\n\tEliminación cancelada.\n")
                system("pause")
                system("cls")
                return

            try:
                indice = int(entrada)
                if 0 <= indice < len(datos):
                    eliminado = datos.pop(indice)
                    with open(archivo, "w", encoding="utf-8") as f:
                        json.dump(datos, f, indent=4)
                    print(f"\n✅ AFD con ID '{eliminado['id']}' eliminado correctamente.")
                    system("pause")
                    system("cls")
                    return
                else:
                    raise IndexError
            except (ValueError, IndexError):
                system("color 4")
                print("\n\tEntrada inválida.")
                system("pause")
                system("cls")


def eliminar_gramatica_por_id(archivo="Almacen/gramaticas.json"):
        GRAMATICA = cargar_gramaticas("Almacen/gramaticas.json")
        if not GRAMATICA:
            system("color 4")
            print("\tNo hay gramaticas para eliminar.")
            system("pause")
            system("cls")
            return

        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)

        while True:
            system("color 2")
            print("\nGramáticas disponibles:\n")
            for i, gramatica in enumerate(datos):
                print(f"\t[{i}] .- ID: {gramatica['id']}")

            entrada = input("\n>> Seleccione el número a eliminar (Enter para cancelar): ").strip()

            if entrada == "":
                system("color 4")
                print("\n\tEliminación cancelada.\n")
                system("pause")
                system("cls")
                return

            try:
                indice = int(entrada)
                if 0 <= indice < len(datos):
                    eliminado = datos.pop(indice)
                    with open(archivo, "w", encoding="utf-8") as f:
                        json.dump(datos, f, indent=4, ensure_ascii=False)
                    print(f"\n✅ Gramática con ID '{eliminado['id']}' eliminada correctamente.")
                    system("pause")
                    system("cls")
                    return
                else:
                    raise IndexError
            except (ValueError, IndexError):
                system("color 4")
                print("\n\tEntrada inválida.")
                system("pause")
                system("cls")

def editar_id_afd(archivo="Almacen/AFDS.json"):
        AFDS = cargar_afds("Almacen/AFDS.json")
        if not AFDS:
            system("color 4")
            print("\tNo hay AFDs para editar.")
            system("pause")
            system("cls")
            return

        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)

        while True:
            system("color 2")
            print("\nAFDs disponibles:\n")
            for i, afd in enumerate(datos):
                print(f"\t[{i}] .- ID actual: {afd['id']}")

            entrada = input("\n>> Seleccione el número a editar (Enter para cancelar): ").strip()

            if entrada == "":
                system("color 4")
                print("\n\tEdición cancelada.\n")
                system("pause")
                system("cls")
                return

            try:
                indice = int(entrada)
                if 0 <= indice < len(datos):
                    nuevo_id = input(f"\n>> Ingrese el nuevo ID para el AFD '{datos[indice]['id']}': ").strip()
                    if nuevo_id == "":
                        print("\n\tID no puede estar vacío.")
                    else:
                        datos[indice]['id'] = nuevo_id
                        with open(archivo, "w", encoding="utf-8") as f:
                            json.dump(datos, f, indent=4, ensure_ascii=False)
                        print("\n✅ ID del AFD actualizado correctamente.")
                        system("pause")
                        system("cls")
                        return
                else:
                    raise IndexError
            except (ValueError, IndexError):
                system("color 4")
                print("\n\tEntrada inválida.")
                system("pause")
                system("cls")

def editar_id_gramatica(archivo="Almacen/gramaticas.json"):
        GRAMATICA = cargar_gramaticas("Almacen/gramaticas.json")
        if not GRAMATICA:
            system("color 4")
            print("\tNo hay gramaticas para editar.")
            system("pause")
            system("cls")
            return

        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)

        while True:
            system("color 2")
            print("\nGramáticas disponibles:\n")
            for i, gramatica in enumerate(datos):
                print(f"\t[{i}] .- ID actual: {gramatica['id']}")

            entrada = input("\n>> Seleccione el número a editar (Enter para cancelar): ").strip()

            if entrada == "":
                system("color 4")
                print("\n\tEdición cancelada.\n")
                system("pause")
                system("cls")
                return

            try:
                indice = int(entrada)
                if 0 <= indice < len(datos):
                    nuevo_id = input(f"\n>> Ingrese el nuevo ID para la gramática '{datos[indice]['id']}': ").strip()
                    if nuevo_id == "":
                        print("\n\tID no puede estar vacío.")
                    else:
                        datos[indice]['id'] = nuevo_id
                        with open(archivo, "w", encoding="utf-8") as f:
                            json.dump(datos, f, indent=4, ensure_ascii=False)
                        print("\n✅ ID de la gramática actualizado correctamente.")
                        system("pause")
                        system("cls")
                        return
                else:
                    raise IndexError
            except (ValueError, IndexError):
                system("color 4")
                print("\n\tEntrada inválida.")
                system("pause")
                system("cls")



def limpiar_archivos():
        archivos = ["Almacen/AFDS.json", "Almacen/gramaticas.json"]

        while True:
            system("color 6")
            print("⚠️ Esta acción eliminará TODO el contenido de los archivos:")
            for archivo in archivos:
                print(f"    - {archivo}")
            print("\n\t¿Estás seguro de que deseas continuar?\n")
            print("\t[1] Sí, limpiar archivos")
            print("\t[2] No, volver al menú\n")

            try:
                opcion = int(input(">> "))
            except ValueError:
                system("color 4")
                print("\n\tOpción inválida.")
                system("pause")
                system("cls")
                continue

            match opcion:
                case 1:
                    for archivo in archivos:
                        with open(archivo, "w", encoding="utf-8") as f:
                            f.write("[]")
                    system("color 2")
                    print("\n✅ Archivos limpiados exitosamente.")
                    system("pause")
                    system("cls")
                    return
                case 2:
                    system("cls")
                    return
                case _:
                    system("color 4")
                    print("\n\tOpción no válida.")
                    system("pause")
                    system("cls")

