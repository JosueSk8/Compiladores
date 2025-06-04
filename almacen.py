
from GuardarAFD import cargar_afds

AFD_REGULAR = cargar_afds("ER.json")
AFDS = cargar_afds("AFDS.json")

ER = AFD_REGULAR[0]
AFD_GRAMATICA = AFD_REGULAR[-1]
AFNS = []



