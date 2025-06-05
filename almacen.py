
from GuardarAFD import cargar_afds
from GuardarGramatica import cargar_gramaticas

AFD_REGULAR = cargar_afds("ER.json")
AFDS = cargar_afds("AFDS.json")

ER = AFD_REGULAR[0]
AFD_GRAMATICA = AFD_REGULAR[1]
AFNS = []

GRAMATICAS = cargar_gramaticas()

#cadena = """E -> T Ep; Ep -> OR T Ep|ε; T -> C Tp; Tp -> conc C Tp | ε; C-> F Cp; Cp -> CerrPos Cp | CerrKleen Cp | Opc Cp | ε; F-> ParIzq E ParDer | simb;"""
