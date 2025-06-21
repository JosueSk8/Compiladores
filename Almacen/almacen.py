
from Almacen.GuardarAFD import cargar_afds
from Almacen.GuardarGramatica import cargar_gramaticas

AFD_REGULAR = cargar_afds("Almacen/ER.json")
AFDS = cargar_afds("Almacen/AFDS.json")

ER = AFD_REGULAR[0]
AFD_GRAMATICA = AFD_REGULAR[1]

AFNS = []

GRAMATICAS = cargar_gramaticas()



