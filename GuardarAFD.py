import json
import os
from Transicion import Transicion
from AFD import AFD

def guardar_afns_json(nuevo_afd, filename="afds.json"):
    """Guarda un AFD en un archivo JSON, sin sobrescribir los anteriores."""
    
    # Verificar si el archivo existe
    if os.path.exists(filename):
        # Leer el contenido existente
        with open(filename, "r", encoding="utf-8") as file:
            try:
                afds = json.load(file)
            except json.JSONDecodeError:
                afds = []  # Si el archivo está vacío o tiene formato incorrecto
    else:
        afds = []

    # Convertir el nuevo AFD a diccionario y agregarlo a la lista
    afds.append(nuevo_afd.to_dict())

    # Guardar toda la lista en el archivo
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(afds, file, indent=4, ensure_ascii=False)

    print(f"\n AFD guardado correctamente en {filename}")


def cargar_afds():
    archivo = "afds.json"
    afds = []

    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        with open(archivo, "r") as file:
            afds_json = json.load(file)

            for afd_data in afds_json:
                # Usar el constructor alternativo `from_json`
                afd = AFD.from_json(afd_data)
                afds.append(afd)

            print(f"{len(afds)} AFDs cargados correctamente.")
    else:
        print("No hay AFDs guardados. Iniciando lista vacía.")

    return afds




