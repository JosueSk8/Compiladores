import json
import os
from Transicion import Transicion
from AFD import AFD

ARCHIVO_JSON = "afds.json"


def guardar_afns_json(nuevos_afds, archivo=ARCHIVO_JSON):
    """
    Guarda múltiples AFDs en un archivo JSON sin sobrescribir los existentes.
    """
    # Verificar si el archivo existe y tiene contenido
    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)  # Cargar AFDs existentes
    else:
        datos = []

    # Agregar los nuevos AFDs a la lista
    for afd in nuevos_afds:
        transiciones = [
            {
                "origen": trans.origen.nombre,
                "simbolo": trans.simbolo,
                "destino": trans.destino.nombre
            }
            for trans in afd.transiciones_AFD
        ]

        estados = [
            {"nombre": estado.nombre, "token": estado.getToken()} for estado in afd.estados
        ]
        estados_aceptacion = [estado.nombre for estado in afd.estados if estado.es_aceptacion]

        datos.append({
            "id": afd.id,
            "estados": estados,
            "alfabeto": list(afd.alfabeto),
            "estado_inicial": afd.estado_inicial.nombre,
            "estados_aceptacion": estados_aceptacion,
            "transiciones": transiciones,
            "expresion": afd.expresion,

        })

    # Guardar todos los AFDs (nuevos + existentes)
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4)

    print(f"{len(nuevos_afds)} AFD(s) guardado(s) correctamente en {archivo}")


def cargar_afds(archivo=ARCHIVO_JSON):
    """
    Carga múltiples AFDs desde un archivo JSON.
    """
    afds = []

    if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
        with open(archivo, "r", encoding="utf-8") as file:
            afds_json = json.load(file)

            for afd_data in afds_json:
                afd = AFD.from_json(afd_data)
                afds.append(afd)

            print(f"{len(afds)} AFD(s) cargado(s) correctamente.")
    else:
        print("No hay AFDs guardados. Iniciando lista vacía.")

    return afds


# Ruta del archivo JSON
