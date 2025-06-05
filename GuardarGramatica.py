import json
import os

ARCHIVO_GRAMATICAS = "gramaticas.json"



def guardar_gramatica(nueva_gramatica, archivo=ARCHIVO_GRAMATICAS):
    """
    Guarda una gramática válida en un archivo JSON con un ID incremental.
    """
    # Cargar gramáticas existentes
    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    else:
        datos = []

    # Obtener nuevo ID
    nuevo_id = len(datos) + 1

    # Crear entrada y agregarla
    datos.append({
        "id": nuevo_id,
        "gramatica": nueva_gramatica.strip()  # Elimina espacios innecesarios
    })

    # Guardar de nuevo
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)  # No escapa caracteres Unicode

    print(f"Gramática guardada con ID {nuevo_id} ✅")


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
