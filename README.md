# Compiladores

Este es el repositorio del proyecto de compiladores


#Como usar el Compilador

1. Primero se debera de crear un conjunto de  AFNS por el menu de Thompson, ya sea que se construya de forma manual o usando la opcion [7] de construccion por expresion regular que es de forma mas rapida

1.1 Para construir un AFN mediante expresion regular usando la opcion [7] funciona de la siguiente manera. Primero nos pedira una expresion regular,nuestro lenguaje para construir expresiones regulares es la siguiente
Σ = {|,),L,.,D,+,*,(,?} esto quiere decir que solo podremos usar estos simbolos
al querer crear una expresion regular

1.2 Para poder construir un AFN mediante expresion regular tiene la siguiente sintaxis, L representa una letra del abecedario, esto indica que podremos usar letras de la A-Z,a-z y D representa numeros 0-9
un ejemplos de expresiones regulares

a       : expresion que solo acepta la letra a
a.b     : expresion que acepta a y b concatenados
a|b     : expresion que acepta a o b pero no ambas
(a|b)*  : expresion que acepta a o b n >= 0 veces o la cadena vacia
(a|b)+  : expresion que acepta a o b n >= 1 veces
(a|b)?  : expresion que acepta a o b o la cadena vacia

#Errores comunes

si queremos concatenar una expresion por ejemplo que me acepta una cadena de dos digitos 
un error podria ser poner la expresion como DD y esto seria un error, para corregir esto
se debe de usar la operacion "." (punto) para usar la concatenacion y asi de esta manera
tendriamos D.D


otro error es tener una expresion y no cerrar los parentesis como este ejemplo (a.b+)|(c?|d
esto me daria un error ya que no aceptaria la cadena, siempre que abramos un parentesis debemos 
asegurarnos de cerrarlo para evitar errores, ejemplos de errores

Error               |           Solucion            |       Descripcion
-----------------------------------------------------------------------------------------
(ab)+               |        (a.b)+                  |      Falto punto para concatenar
(a.b)*(c|d)?        |        (a.b)*.(c|d)?           |      Falto punto para concatenar
a+b+c+              |        a+.b+.c+                |      Falto punto para concatenar
((a+.b)+|(a.c+)*?   |        ((a+.b)+|(a.c+)*)?      |      Falto cerrar el ultimo parentesis



#Expresiones regulares con simbolos Reales

Si nosotros queremos crear expresiones regulares que nos acepten simbolos reales como por ejemplo de la
[A-Z][a-z] o digitos [0-9] no tendriamos la necesidad de crear una expresion como (a|b|c|d.....|z)+ o 
(0|1|2|3....|9)+ ya que seria tardado, para poder simplicar esto basta con poner una L para tener todo el conjunto de letras (no simbolos especiales como @, #,$ etc...) entonces como se habia mencionado antes tenemos los siguientes simbolos

L = [A-Z][a-z]  : abecedario
D = [0-9]       : numeros del 0 al 9
S = " "         : espacio
T = "\t"        : tabulador

#Simbolos especiales

si nosotros queremos agrear simbolos especiales se van a tener que crear de forma manual con la opcion [1] Crear AFN Basico y asi todos los que queramos y luego concatenarlos o unirlos usando 
las opciones de Thompson, dependiendo de lo que queremos hacer, ya que por ejemplo si queremos crear un AFN que acepte el punto "." y lo queremos hacer mediante la expresion regular, este nos arrojara un error ya que punto es un simbolo de la terminal y no la va aceptar, la solucion es pasarlo por la opcion [1] Crear AFN Basico de forma manual y asi solucionarlo

#Evaluar Cadena

Si queremos saber que nuestro Automata esta bien estructurado podemos usar la opcion [7] Leer cadena.
Ingremos la cadena como por ejemplo si mi expresion regular es (a|b)+ yo podria ingresar cadenas como [a,b,abbb,aaaabaaaaababbbab,....] y si las acepta es porque esta bien pero si ingreso una cadena como la cadena vacia, me mandaria errror ya que esta expresion no acepta cadenas vacias ya que para que una expresion me acepte la cadena vacia tendria que tener una expresion como (a|b)* y asi me aceptaria las siguientes cadena
[" ",a,b,aaabb,aabbbb,.....], lo mismo tiene el Menu AFD en la opcion [4] Leer cadena Mediante AFD que funciona de la misma manera


#El menu AFD

El menu AFD tambien cuenta con la opcion [1] Crear AFD mediante expresion regular y se utiliza de la misma manera, el unico detalle es que no va generar tokens en los estados de aceptacion y esto implica
que si queremos pasarlo al analizador lexico nos mandara un error

#Imprimir Automatas

En el Menu Thompson como en el Menu AFD tenemos las opciones de mostrar los Automatas, [3] Mostrar AFD
[8] Mostrar Diagrama del AFN, esto nos ayudara a ver como se visualiza el Automata,sin duda en la terminal se imprimiran los datos del AFD como los estados, transiciones,expresion regular etc.. pero en
el caso del AFD se imprimiran datos extras como los Tokens que se generaron, teniendo en cuenta que para tener 
tokens asignados al AFD se debera de pasar por la union de automatas para analizador lexico que se explicara
mas adelante


2. Una vez ya teniendo n AFNS, se debera de pasar por la opcion [3] Union de automatas para analizador lexico para poder unir de forma especial (no Thomsom), los automatas, ten en cuenta que el orden que se
vayan ingresando se les asignara un token a cada estado de aceptacion de tipo int empezando del 10 e ira aumentando el token en 10 en 10 es decir [10,20,30....n]



3. Ya pasado por la opcion 3, nos dirigimos a la opcion [2] Construir AFD y de ahi nuevamente la opcion
[2] Convertir AFN a AFD, asi para que nuestro AFN que juntamos se convierta  a un AFD y lo seleccionamos, ten en cuenta que todos los AFNS que se crearon anteriormente,los que se seleccionaron para la union del
analizador lexico ya no apareceran en la lista ya que se quitaron y todos se unieron a uno solo

Podremos usar la opcion [3] Mostrar AFD para ver el diagrama de nuestro Automata, los AFDS que creemos
se guardaran en un archivo JSON asi para en un futuro utilizar el AFD y no volverlo a construir de cero
sin embargo los AFNS no se guardan, solo se existen al momento de ejecucion

#Analizador Lexico

4. Ya teniendo el AFD podremos usar el Analizador Lexico en con la opcion [4] del menu principal, nos mostrara la lista de nuestros AFDS y seleccionamos el que queremos analizar lexicamente, nos mostrara
2 opciones  [1] Usar cadena simbolica (ej. DDD.D+LDLL), [2] Usar cadena real (ej. 123.4+Hola) la opcion
1 analizara cadenas cuando creamos los AFNS como D = digito, L = Letra, = S = espacio, T = Tabulador
con la opcion 2 podremos remplazar esos simbolos a una cadena real como por ejemplo "Hola mundo" dependiendo del lenguaje que creamos siempre y cuando nuestro AFD acepte esos simbolos

Al final nos imprimira una tabla con la cadena que asignamos separado en tres columnas, lexema, token y la posicion, esto nos ayuda a ver que tokens tiene cada clase lexema y ver en que posicion de la cadena se encuentra, tambien como lo imprime con colores es mas facil de identificar

#Errores Lexicos

Si en nuestro AFD no definimos el S que seria el espacio o cualquier otro simbolo y lo analizamos lexicamente y luego metemos una cadena con un simbolo que no esta definido nos mandara un error lexicamente


#Analizadores Sintaticos

#Calculadora

5. En el menu Analisis sintatico tenemos la opcion [1] que nos representa una calculadora.
Para que esta funcione debemos crear un AFD que tenga como lenguaje las operaciones basicas de una calculadora [+,-,*,/,(,)] con un lenguaje que acepte digitos enteros como D o si queremos meter valores flotantes crear la expresion para numeros flotantes, una vez teniendo el AFD la seleccionamos y metemos una expresion Aritmetica y esta nos las va evaluar Lexicamente y Sintaticamente por Descenso Recursivo, por ejemplo si mi expresion es (2+7)/3 no tendriamos ningun error ya que lexicamente la esta evaluando correctamente y sintaticamente, pero un error seria poner (3+2)/2+, lexicamente no tendriamos errores pero sintaticamente si ,ya que nuestra cadena esta terminando en un simbolo + y esto no lo puede evaluar, pero si meto una expresion como (  2  +  1  )  /   3, mi analizador sintatico me la va aceptar pero tendriamos errores lexicos es los espacios si es que no los definimos en nuestro AFD,pero si definimos los espacios en nuestro AFD no habria ningun error


#Descenso Recursivo Gramaticas de gramaticas

Esta opcion nos sirve para crear gramaticas para hacer uso del Analizador Sintatico LL1
paa poder crear una gramatica es importante la sintaxis ya que no sera aceptada
un ejemplo de una gramatica es la siguiente:

"E -> T Ep; Ep -> OR T Ep|ε; T -> C Tp; Tp -> conc C Tp | ε; C-> F Cp; Cp -> Pos Cp | Kleen Cp | Opc Cp | ε; F-> PIzq E PDer | simb;" 

para evitar escribir el simbolo de epsilon en la cadena escribimos "eps" y con esto nuestro sistema lo va interpretar como el simbolo original ε

entonces nosotros al querer construir una gramatica escribiriamos 

E -> T Ep; Ep -> OR T Ep|eps; T -> C Tp; Tp -> conc C Tp | eps; C-> F Cp; Cp -> Pos Cp | Kleen Cp | Opc Cp | eps; F-> PIzq E PDer | simb;

y el sistema lo va a tomar como E -> T Ep; Ep -> OR T Ep|ε; T -> C Tp; Tp -> conc C Tp | ε; C-> F Cp; Cp -> Pos Cp | Kleen Cp | Opc Cp | ε; F-> PIzq E PDer | simb;


#Errores al crear gramaticas

1. Ten en cuenta que cada simbolo no terminal siempre debera de aparecer al inicio despues de un punto y coma, asi el programa sabe que despues de un punto y coma viene un simbolo no terminal, si no colocamos los puntos y comas tendremos errores y no la va aceptar.


2. Tambien es importante que al inicio de una gramatica no inicie con un espacio, a pesar que mi analizador lexico si acepta los espacios en blanco, pero al inicio de la cadena iniciar con el simbolo inicial

3. Usar el simbolo | para separar las gramaticas ya que si no los ponemos tendremos errores y de igual forma usar los espacios en blanco para separar los simbolos, por ejemplo si tengo un simbolo no terminal E y quiero que este simbolo tenga su derivada lo podria poner como Ep sin espacios,
no puedo crear gramaticas como este otro ejemplo E -> TEp; ya que el analizador lexico lo vera como un solo simbolo entonces la mejor manera es ponerlo con espacios E -> T Ep; 

4. Los simbolos de la gramatica son libres de poner pero se recomienda no usar cadenas largas como por ejemplo parenstesisDerecho, si no ponerlo de una forma mas simplificada como pDer.

Si la gramatica es aceptada correctamente se guardara en un archivo JSON para poder cargarlo despues  y usarlo con otros analizadores, de esta manera ya no tendremos que crear gramaticas desde cero


#Analizado Sintatico LL1

Ya para poder usar este Analizador se requiere de una gramatica creada con la opcion [2] Descenso Recursivo  gramaticas de gramaticas que ya se explico su uso en el paso anterior, seleccionamos una gramatica y al instante nos mostraran unas tablas LL1, first y follow etc. Despues nos pedira asignar tokens de forma manual para nuestro simbolos terminales, pero aqui es muy importante asignar los mismos tokens que tenemos en nuestro AFD.

Ejemplo: si tengo un AFD para expresiones regulares, yo ya tengo definido mis tokens de esta manera como se muestra en la siguiente tabla.
si no recordamos los tokens de nuestro AFD podemos usar las opcion de Mostrar AFD que se encuentra en el menu de AFD para poder imprimirlo

Tokens de mi AFD

  Nombre                |    E.R.      | Token
  _______________________________________________

or                      |      |       |      10
concatenacion           |      .       |      20
mas                     |      +       |      30
producto                |      *       |      40
opcional                |      ?       |      50      
parentesis izquierdo    |      (       |      60
parentesis derecho      |      )       |      70
simbolo                 |    (D|L)*    |      80

sin embargo tengo mi gramatica creada para expresiones regulares que es

E -> T Ep; 
Ep -> OR T Ep|ε; 
T -> C Tp; 
Tp -> conc C Tp | ε; 
C-> F Cp; 
Cp -> Pos Cp | Kleen Cp | Opc Cp | ε; 
F-> PIzq E PDer | simb;

Agrupando los simbolos lo tenemos de la siguiente manera

=============================================
|  Símbolo   |     Tipo         |
---------------------------------------------
| C           | No Terminal     |
| Cp          | No Terminal     |
| E           | No Terminal     |
| Ep          | No Terminal     |
| F           | No Terminal     |
| T           | No Terminal     |
| Tp          | No Terminal     |
=============================================
| Kleen       | Terminal        |
| OR          | Terminal        |
| Opc         | Terminal        |
| PDer        | Terminal        |
| PIzq        | Terminal        |
| Pos         | Terminal        |
| conc        | Terminal        |
| simb        | Terminal        |
=============================================


El programa nos pedira asignar un token a cada simbolo terminal de forma manual y como habiamos comentado antes se deben se asignar los mismos tokens del AFD, entonces quedaria de la siguiente manera





  Nombre                |    E.R.      | Token        |  Simbolo Terminal  |   Token asignado 
  ___________________________________________________ |_________________________________________
or                      |      |       |      10      |         prod        |        10
concatenacion           |      .       |      20      |         conc        |        20
mas                     |      +       |      30      |         Pos         |        30
producto                |      *       |      40      |         Kleen       |        40
opcional                |      ?       |      50      |         Opc         |        50
parentesis izquierdo    |      (       |      60      |         PIzq        |        60
parentesis derecho      |      )       |      70      |         PDer        |        70
simbolo                 |    (D|L)*    |      80      |         simb        |        80

Como podemos observar se le asigno los mismos tokens del AFD a los simbolos terminales es
importante asignar los mismos tokens ya que si no lo hacemos de esta manera, tendriamos un error al querer hacer
un analisis LL1

Se nos creara un nuevo token $ = 0 de forma automatica para que nos ayude a hacer el analisis LL1 y verificar que la cadena que se analizara haya llegado a su fin

Depues de asignar los tokens nos pedira el AFD,es importante seleccionar el AFD que coincida con la gramatica ya que si seleccionamos otro, tendremos errores 

Una vez teniendo el AFD seleccionado nos pedira analizar una cadena, esta cadena se analizara de forma
lexicamente y Sintaticamente y al final nos mostrara la tabla de la pila con su cadena y la accion. como por ejemplo si queremos analizar la cadena (a|b+)*
                                                                                                
Primero nos la analizara lexicamente y luego sintaticamente, si la cadena esta bien sintaticamente mostrara un mensaje como: Cadena aceptada

si pongo una cadena como (a|b+* lexicamente no habria error pero tendriamos un error sintatico y la mostrara un mensaje como: Error de análisis 

ahora podemos poner una cadena como (a  |  b)*, la cadena se analizara correctamente sintaticamente, pero lexicamente tendriamos error si es que no definimos los espacios en el AFD 


#Actualizacion 10/06/2025

Se han agregado nuevas mejoras para la comonidad del usuario ya que al momento de seleccionar una opcion por error de cualquier menu
este nos pedia un AFD,AFN o gramatica y teniamos la obligacion de seleccionar uno sin tener la opcion de salir
ahora con esta nueva actulizacion si deseamos cancelar solo basta con oprimir enter para salir y asi ya no tenemos la obligacion de seguir los pasos del menu

Tambien se agrego que al momento de crear un AFN este se guarda como su expresion regular y ya no como un id como AFD 1, AFD 2 etc... con la facilidad del usuario
que pueda identificar los AFNs.

Al crear un AFD o gramatica ahora nos pedira un ID o podemos guardarlo con el nombre que nosotros queremos, si en un futuro deseamos eliminar un AFD o gramatica
tambien se agrego la opcion de Opciones en el menu principal para editar el id de nuestro AFD o gramatica o podemos eliminarlo, tambien se agrego la opcion
de restaurar archivos que simplemente nos ayuda a formatear de forma rapida y limpiar todo lo que teniamos guardado, recuerda que los AFNs no se guardan, solo existen en
el modo de ejecucion


#Analizador Sintatico LR(0)

Para este analizador sintatico se requiere de una gramatica aumentada, por ejemplo: 
Ep -> E; E -> E + T | E - T | T ; T -> T * F | T / F | F ; F -> ( E ) | num; 
ya que si no cuenta con la produccion aumentada no podremos analizar sintaticamente LR(0).  

la produccion aumentada es tener este termino al inicio de la gramatica (Ep -> E )

Al momento de iniciar la gramatica nos preguntara si queremos imprimir el automata LR0, si deseamos imprimirlo nos generara un PDF con el automata , Luego nos imprimira la tabla  LR(0) donde la r significa reducir y el numero de a lado es el numero de regla. y la d de desplazamiento con el numero de regla

#Asignacion de tokens a los simbolos terminales

De igual manera debebos asignar tokens que coincida con el AFD como el ejemplo del Analizador LL(1) ya que si no fallara el analisis y tendremos problemas. si nuestros tokens fueron asignados de manera correcta, al momento de ingresar una cadena sigma que sera analizada por el analizador lexico  nos mostrara la tabla y un arreglo de numeros
de tokens numericos que se analizaran. si nuestra cadena fue ingresada correctamente entonces obtendremos un resultante correcto