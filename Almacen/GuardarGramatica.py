import json
import os

ARCHIVO_GRAMATICAS = ("Almacen/gramaticas.json")


def guardar_gramatica(nueva_gramatica, archivo=ARCHIVO_GRAMATICAS):
    """
    Guarda una gramática válida en un archivo JSON con un ID personalizado.
    """
    # Cargar gramáticas existentes
    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    else:
        datos = []

    # Pedir al usuario el ID personalizado
    while True:
        nuevo_id = input("\n\nIngresa un ID único para la gramática: ").strip()

        # Validar que no exista ya ese ID
        if any(g["id"] == nuevo_id for g in datos):
            print(f"⚠️ Ya existe una gramática con el ID '{nuevo_id}'. Elige otro .")
        elif nuevo_id == "":
            print("⚠️ El ID no puede estar vacío.")
        else:
            break

    # Crear entrada y agregarla
    datos.append({
        "id": nuevo_id,
        "gramatica": nueva_gramatica.strip()
    })

    # Guardar de nuevo
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

    print(f"Gramática guardada con ID '{nuevo_id}' ✅")


def cargar_gramaticas(archivo=ARCHIVO_GRAMATICAS):
    """
    Carga todas las gramáticas guardadas en el archivo JSON.
    """
    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        print("No hay gramáticas guardadas.")
        return []
