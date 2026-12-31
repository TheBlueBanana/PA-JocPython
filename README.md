# Introducció

Aquest és el joc desenvolupat pel segon projecte de programació de l'assignatura de programació avançada del grau de matemàtiques de la UAB el curs 2026-2027

L'objectiu del joc és portar la pilota a la porteria contrària. No obstant, no hi ha un objectiu de punts marcat. Això queda a elecció de l'usuari

# Execució

Per executar el joc cal executar l'arxiu *joc.py*

# Controls:
- *ESPAI*: Executa l'acció que correspongui. Selecció de personatge, direcció o llançament
- *ESCAPE*: Torna enrere en els passos de selecció de personatge o direcció
- *FLETXA DRETA*, *FLETXA ESQUERRA*: Durant la fase de selecció de jugadors, alternen el jugador seleccionat per ordre
- *W*, *A*, *S*, *D*: Mouen la càmera lliurement
- *R*: Reseteja el joc

## Controls de test:
- *T*: Dona un impuls aleatori a cada entitat (pilota, jugadors i enemics)
- *W*, *A*, *S*, *D*: Mouen la pilota lliurement

# Sobre el JSON:
He afegit una col·lecció de paràmetres extra al JSON original per controlar diferents paràmetres del programa. En l'arxiu del propi repositori podeu veure un exemple amb tots els paràmetres que he inclós.

Voldria destacar especialment el camp "test_features_on", que controla si els controls de test són o no accessibles i pot ser útil per fer proves. Per defecte està activat donat que el projecte només pretén ser accessible en un entorn acadèmic.

La ausència d'algun dels paràmetres extra, però, no comporta cap impediment per l'execució del joc ja que aquest té valors per defecte que seran assignats en cas que aquests quedin deserts.
