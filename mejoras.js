/* CIC Reportes – mejoras del formulario (lista de válvulas, validaciones, no encontrada, visita fallida). */
(function () {
  var CAT = {"FLORIDABLANCA":[{"c":"T003B","s":"EL BOSQUE","d":"CLL 25 CON CR 24 Y 25 FRENTE A SECTOR A TORRE 4","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T003C","s":"EL BOSQUE","d":"CR 27 PARALELA SECTOR B AGR-3 TORRE 2 EL BOSQUE","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T003D","s":"EL BOSQUE","d":"CR 27 PARALELA SECTOR B AGR-3 TORRE 2 EL BOSQUE","dm":"3\"","m":"FLORIDABLANCA","z":""},{"c":"T004","s":"EL BOSQUE","d":"CR 23 ANDÉN FRENTE A SECTOR EL AGR-1 TORRE 3 EL BOSQUE","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"P0613","s":"CLUB HOUSE III","d":"TRANSV. 154 MIRADOR DEL VALLE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0592","s":"CAÑAVERAL","d":"COUNTRY LIVING","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"T147","s":"CLUB HOUSE GOLD","d":"SALIDA IZQUIERDA TRANSV. EL BOSQUE CLUB HOUSE GOLD","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T152","s":"SIERRA COLINA","d":"DIAGONAL A LA PORTERÍA DE SIERRA COLINA","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T153","s":"AGUA GINEBRA","d":"TRANSVERSAL EL BOSQUE AGUA GINEBRA","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T154","s":"AGUA GINEBRA","d":"TRANSVERSAL EL BOSQUE AGUA GINEBRA","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T172","s":"CONJUNTO RESIDENCIAL IRAWA","d":"CONJUNTO RESIDENCIAL IRAWA","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"P0553","s":"ALTOS DEL VALLE","d":"TRANSV. 154 # 157 - 65 PORTERÍA ALTOS DEL VALLE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0554","s":"CONDOMINIO PARQUE CAÑAVERAL","d":"TRANSV. 154 # 157A - 89 PORTERÍA PARQUE CAÑAVERAL","dm":"1\"","m":"FLORIDABLANCA","z":""},{"c":"P0555","s":"VISTA AZUL","d":"CIRCUNVALAR 25 # 152 - 197 PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0597","s":"BARANOA","d":"IZQUIERDA ENTRADA BARANOA","dm":"1\"","m":"FLORIDABLANCA","z":""},{"c":"P0615","s":"SIERRA COLINA","d":"CLL 158 # 18 - 54 ESQUINA SIERRA COLINA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0617","s":"MONTICHELO","d":"ESQUINA CRUZANDO LA CLL 25 # 152 - 97 VISTA AZUL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0618","s":"CONDOMINIO ARAWAK","d":"CONDOMINIO ARAWAK","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0624","s":"TAYRONA II","d":"CLL 158 # 23 - 60 PORTERÍA CONJUNTO TAYRONA II","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0625","s":"CONJUNTO TAYRONA I","d":"CR 21 CON CLL 158 CONJUNTO TAYRONA I","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0626","s":"FOSUNAB","d":"CLL 158 # 20 - 95 DETRÁS DE LA FOSUNAB","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0628","s":"RESERVA CAÑAVERAL","d":"CLL 157 # 154 - 237 RESERVA CAÑAVERAL I Y II","dm":"1\"","m":"FLORIDABLANCA","z":""},{"c":"T001C","s":"CERROS DEL CAMPESTRE","d":"AUTOPISTA FLORIDA 147 - 08 ESQUINA CERROS DEL CAMPESTRE","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T002A","s":"TARRAGONA","d":"CR 23 CON CLL 151C ESQUINA PEATONAL TARRAGONA","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T002B","s":"TARRAGONA","d":"CR 22 CON CLL 152 ESQUINA URBANIZACIÓN SAN ÁNGEL","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T135A","s":"RIO FRIO","d":"TRANSVERSAL EL BOSQUE - CRUCE RÍO FRÍO","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T135B","s":"RIO FRIO","d":"TRANSVERSAL EL BOSQUE - CRUCE RÍO FRÍO","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T145","s":"TAYRONA I","d":"CONJUNTO TAYRONA I CR 21 CON CLL 158","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"P0340","s":"URBANIZACIÓN LA PERA","d":"CR 25 # 28A - 10 LA PERA ANTES DE LA PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0340A","s":"CC CAÑAVERAL","d":"POR LA CR 25 FRENTE A C.C. CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0340B","s":"URBANIZACIÓN LA PERA","d":"AVENIDA 29 CON CR 25 ESQUINA LA PERA","dm":"1\"","m":"FLORIDABLANCA","z":""},{"c":"P0341","s":"CAÑAVERAL","d":"CLL 30 # 22 - 21 ESQUINA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0341A","s":"MONTELLANO CAMPESTRE","d":"CR 22 # 29 - 88 IZQUIERDA PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0341B","s":"PARQUE CENTRAL CAÑAVERAL","d":"CLL 30A # 23 - 45 IZQUIERDA PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0342","s":"CAÑAVERAL","d":"POR LA CLL 31 CON CR 23 ESQUINA BANCO","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0342B","s":"BELHORIZONTE IV ETAPA","d":"CR 23 # 31 - 49 IZQUIERDA PORTERÍA BELHORIZONTE IV","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0342C","s":"BELHORIZONTE IV ETAPA","d":"CR 23 # 31 - 49 DERECHA PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0342D","s":"CAÑAVERAL","d":"CLL 31 # 23 - 119 FRENTE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0343","s":"HOYO EN UNO","d":"CLL 30 # 21 - 30","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0343A","s":"LA CALLEJA","d":"CR 20 # 32 - 43 FRENTE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0343B","s":"CAÑAVERAL CAMPESTRE","d":"CLL 31 # 22 - 67 CRUZANDO LA CALLE CAÑAVERAL CAMPESTRE I","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0344","s":"LA PENINSULA - PALO ALTO","d":"CR 21 CON CLL 35 ESQUINA CONJUNTO PALO ALTO","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0344A","s":"TORRES DEL CLUB","d":"CR 21 # 35 FINAL DE LA CALLE ANDÉN TORRES DEL CLUB","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0344B","s":"RIO FRIO ANILLO VIAL","d":"ANILLO VIAL - GIRÓN KM 15 ANTES DEL VIVERO EL PALMAR","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0345","s":"QUINTAS DEL CAMPESTRE","d":"CR 21 # 35 - 264 PORTERÍA QUINTAS DEL CAMPESTRE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0345A","s":"LA CALLEJA - CAMINO REAL","d":"CR 21 # 32 - 202 PORTERÍA CAMINO REAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0346","s":"LA PENINSULA CAÑAVERAL","d":"CR 22 # 32 - 80 PORTERÍA PENÍNSULA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0347","s":"MEDINA DEL CAMPO","d":"CR 22A CON CLL 35 ESQUINA MEDINA DEL CAMPO","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0348","s":"ALTOS DE CAÑAVERAL CAMPESTRE","d":"CLL 35 CON DIAGONAL 23 ALTOS DE CAÑAVERAL CAMPESTRE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0348A","s":"CAÑAVERAL CAMPESTRE III ETAPA","d":"CLL 35 ENTRE CR 22B Y CR 23 CAÑAVERAL CAMPESTRE III","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0348B","s":"CAÑAVERAL - IBIZA","d":"CR 23 # 35A - 54 FRENTE A EDIFICIO IBIZA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0349","s":"ALTOS DE CAÑAVERAL CAMPESTRE","d":"CLL 35 PARQUEADERO ALTOS DE CAÑAVERAL CAMPESTRE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0349A","s":"BELHORIZONTE V ETAPA","d":"CLL 35 ENTRE CR 23 Y 24 BELHORIZONTE V","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0351","s":"ALTOS DE CAÑAVERAL CAMPESTRE","d":"CR 24 # 35 - 30 PARQUEADERO VISITANTES","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0353","s":"ALTOS DE CAÑAVERAL IV","d":"CR 24 # 35 - 191 DERECHA PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0354","s":"ALTOS DE CAÑAVERAL CAMPESTRE CASAS","d":"CR 24 # 35 - 198 ALTOS DE CAÑAVERAL CAMPESTRE CASAS","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0355","s":"VILLA CAÑAVERAL","d":"CR 24 # 35 - 200 PORTERÍA VILLA CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0355A","s":"VILLA CAÑAVERAL","d":"CR 24 # 35 - 200 VILLA CAÑAVERAL FRENTE A CASA 2A","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0356","s":"SANTA MARIA DE CAÑAVERAL","d":"CR 25 # 36 - 84 PORTERÍA SANTA MARÍA DE CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0357","s":"ALAMEDA CAÑAVERAL","d":"CLL 42 CON CR 25 FRENTE A BLOQ. 3 ALAMEDA CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0357A","s":"ALAMEDA CAÑAVERAL","d":"CLL 42 CON CR 25 FRENTE A BLOQ. 4 Y 5 ALAMEDA CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0358","s":"TORRES DE ARAGÓN","d":"CLL 42 CON CR 25 Y 27 FRENTE A BLOQUE 8 TORRES DE ARAGÓN","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0359","s":"PLAZUELA CAÑAVERAL","d":"CLL 42 CON CR 25 Y 27 FRENTE A BLOQUE 6 TORRES DE ARAGÓN","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0359A","s":"SAN DIEGO APARTAMENTOS","d":"CR 26 # 37 - 32 ENTRADA PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0360","s":"CAÑAVERAL","d":"CLL 31A # 26 - 04","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0360A","s":"CAÑAVERAL","d":"CLL 31 # 24 - 45 FRENTE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0360B","s":"CAÑAVERAL","d":"CR 26 # 30 - 92 MERCAGÁN","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0360C","s":"CAÑAVERAL","d":"CLL 31 # 26 - 59 FRENTE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0360D","s":"TORRES DE CAÑAVERAL I ETAPA","d":"CR 26 CON CLL 31A TORRE 4 FRENTE A TORRES DE CAÑAVERAL I","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0361","s":"CAÑAVERAL","d":"CR 26 # 32 - 06 FRENTE A RESTAURANTE LA CASITA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0362","s":"CAÑAVERAL","d":"CLL 33 # 26 - 04 ESQUINA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0362A","s":"BELHORIZONTE","d":"CR 23 # 33 FRENTE A TORRE 1 BELHORIZONTE III ETAPA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0362B","s":"BELHORIZONTE","d":"CR 23 # 33 FRENTE A TORRE 1 BELHORIZONTE III ETAPA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0362C","s":"BELHORIZONTE III","d":"CR 26 # 33 TORRE 2 DENTRO DE BELHORIZONTE III ETAPA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0363","s":"CERROS DE CAÑAVERAL","d":"CR 26 ENTRE CLL 34 Y 35 FRENTE A CERROS DE CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0364","s":"CONJUNTO BUGANVILIA","d":"CR 26 # 35 - 31 IZQUIERDA PORTERÍA BUGANVILIA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0365","s":"ALTOS DE CAÑAVERAL","d":"CR 26 35A - 26 IZQUIERDA PORTERÍA ALTOS DE CAÑAVERAL I","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0366","s":"ALTOS DE CAÑAVERAL","d":"CR 26 # 35A - 16 ALTOS DE CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0366A","s":"ALTOS DE CAÑAVERAL","d":"CR 26 # 35A - 16 ALTOS DE CAÑAVERAL","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0367","s":"ALTOS DE CAÑAVERAL V","d":"CR 26 # 35 - 170 ANTES DE PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0368","s":"ALTOS DE CAÑAVERAL V","d":"CR 26 # 35 - 170 ANTES DE PORTERÍA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0369","s":"ALTOS DE CAÑAVERAL V","d":"CR 26 # 35 - 170 DENTRO DEL CONJUNTO AL LADO DE LA TORRE 1","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0623","s":"TORRES DEL CLUB","d":"CR 21 # 86 - 88 TORRES DEL CLUB","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0651","s":"CAÑAVERAL","d":"CLL 36 # 22A - 108 FRENTE A PORTERÍA VALTERRA","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"T040","s":"CAÑAVERAL","d":"CR 25 # 30 - 91 FRENTE","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T040A","s":"CAÑAVERAL","d":"CR 26 CON CLL 31 ESQUINA JUMBO CAÑAVERAL","dm":"3\"","m":"FLORIDABLANCA","z":""},{"c":"T041A","s":"CAÑAVERAL CAMPESTRE III","d":"CR 22B CON CLL 31 ESQUINA CAÑAVERAL CAMPESTRE III","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T041B","s":"VILLA CAÑAVERAL","d":"CLL 41 CON CR 24 ESQUINA PORTERÍA VILLA CAÑAVERAL","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T042","s":"CLUB CAMPESTRE","d":"CR 20 CLUB CAMPESTRE","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"T042A","s":"CAÑAVERAL CAMPESTRE I","d":"CLL 35 CON CR 20 ESQUINA CAÑAVERAL CAMPESTRE I","dm":"2\"","m":"FLORIDABLANCA","z":""},{"c":"P0993","s":"COUNTRI MASAI","d":"CRA 17 # 154_93 TRANSVERSAL EL BOSQUE","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P1035","s":"CUERPO DE BOMBEROS FLORIDABLANCA","d":"TRANSVERSAL 154","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0990","s":"CUERPO DE BOMBEROS FLORIDABLANCA","d":"TRANSVERSAL 154","dm":"3/4\"","m":"FLORIDABLANCA","z":""},{"c":"P0678","s":"PARALELA 150","d":"PARALELA 151","dm":"3/4\"","m":"FLORIDABLANCA","z":""}],"GUANENTA":[{"c":"P05","s":"VILLA DEL PRADO","d":"CR 1 CON AVDA GOMEZ SILVA SAN GIL","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P10","s":"LA FERIA","d":"CRA 12E CON CL 32 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P11","s":"VILLA DEL ROSARIO","d":"CL 31C ENTRE CR 13A Y CR 13C MITAD DE LA CUADRA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P14","s":"SANTANDER","d":"CL 27 CON R 27 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P15","s":"VILLA DEL ROSARIO","d":"CR 14A # 29-06 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P16","s":"SAN MARTIN","d":"CL 24A CON CR 15 COSTADO DE CR15#23-69","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P17","s":"LOS PINOS","d":"CR 19 # 19-04 LOS PINOS","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P18","s":"VILLAS DE ALCALA","d":"CR 19 # 19-05 ESQUINA LOTE","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P19","s":"LOS PINOS","d":"CR 19# 15-04 ESQUINA CANCHAS BASQUETBOL","dm":"1\"","m":"SAN GIL","z":"2"},{"c":"P20","s":"VILLA OLIMPICA","d":"CR 19 # 14-56","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P21","s":"LOS PINOS","d":"CR 19 # 15-04","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P22","s":"SAGRADA FAMILIA","d":"CL 15 # 14-80 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P23","s":"SAGRADA FAMILIA","d":"CL 15 # 14-60 ESQUINA- AL FRENTE","dm":"1\"","m":"SAN GIL","z":"2"},{"c":"P25","s":"FAGUD","d":"CL 12 # 18-25 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P26","s":"VILLA CAMPESTRE","d":"CR 19 # 11-71 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P27","s":"INDUSTRIAL","d":"CR 10 # 22-09 COSTADO CL 22","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P28","s":"LA VICTORIA","d":"CR 8 CON CL 21 Y 22 LADO PAR ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P29","s":"LA VICTORIA","d":"CR 7 # 19-33","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P30","s":"CEMENTERIO","d":"CR 7 # 19 A - 38 RESTAURANTE","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P31","s":"CARLOS MARTINEZ","d":"CR 7 # 17-04 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P34","s":"CARLOS MARTINEZ","d":"CR 7 # 15-09","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P35","s":"LA GRUTA","d":"CR 5 # 16-38","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P36","s":"EL CENTRO","d":"CR 7 # 14-51","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P37","s":"SAN CARLOS","d":"CR 7 # 13-16","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P38","s":"EL CENTRO","d":"CR 7 # 11-59","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P40","s":"EL CENTRO","d":"CR 7 # 10-31","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P42","s":"FATIMA","d":"CR 7 ENTRE CL 7A Y CL 8 COSTADO DECL8#7-07","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P44","s":"FATIMA","d":"CL 7 # 5-118","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P46","s":"BARRIO PABLOM","d":"CR 7 # 6-120 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P47","s":"RAGONESSI","d":"CR 8 ENTRE CL 5A Y 6 IMPARES MITAD DE CUADRA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P48","s":"PABLO VI","d":"CR 5 # 6A-32 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P51","s":"NUEVO PABLO VI","d":"CL 5 # 4-36","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P53","s":"URB ALTAMIRA","d":"CL 3C CON CR 8 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P54","s":"EL POBLADO","d":"CL 2 CON CR 9 FRENTE AL CLUB DE LEONES","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P57","s":"BELLA ISLA","d":"CL 2 ENTRE CR 12 Y 12A","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P58","s":"URBANIZACION BELLA ISLA-SECTOR RECODO","d":"ENTADA CONJUNTO PALMERAS DOS","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P61","s":"SAN MARTIN","d":"CARRERA 15A CON CALLE 21 EDIFICIO MADOS","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P62","s":"PABLO VI","d":"CARRERA 5 CON CALLE 6","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P63","s":"FRENTE A LOS ALMENDROS","d":"VIA AEROPUERTO PASANDO ACUASAN","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P64","s":"SAN MARTIN","d":"CL 24A CON CR 15B COSTADO DE CR15B","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P65","s":"SAN MARTIN","d":"CARRERA 14A # 24-22","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P67","s":"ENTRADA A SAN FERMIN","d":"ENTRADA A SAN FERMIN","dm":"1\"","m":"SAN GIL","z":"2"},{"c":"P69","s":"INVASION SAN MARTIN","d":"ENTRADA INVASION SAN MARTIN","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"T01","s":"VILLA DEL PRADO","d":"CR 1 CON AVDA GOMEZ SILVA DESCOMPRESORA SAN GIL","dm":"160 MM","m":"SAN GIL","z":"2"},{"c":"T02","s":"VILLA DEL PRADO","d":"CR 1 CON AVDA GOMEZ SILVA DESCOMPRESORA SAN GIL","dm":"160 MM","m":"SAN GIL","z":"2"},{"c":"T03","s":"VILLA DEL PRADO","d":"CR 1 CON AVDA GOMEZ SILVA DESCOMPRESORA SAN GIL","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T04","s":"VILLA DEL PRADO","d":"CR 1 CON AVDA GOMEZ SILVA DESCOMPRESORA SAN GIL","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T06","s":"VILLA DEL PRADO","d":"CR 1 ENTRADA PUENTE RIO FONCE","dm":"4\"","m":"SAN GIL","z":"2"},{"c":"T07","s":"VILLA DEL PRADO","d":"CR 1 ENTRADA PUENTE RIO FONCE","dm":"90 MM","m":"SAN GIL","z":"2"},{"c":"T08","s":"VILLA DEL PRADO","d":"CR 1 SALIDA PUENTE RIO FONCE","dm":"4\"","m":"SAN GIL","z":"2"},{"c":"T09","s":"VILLA DEL PRADO","d":"CR 1 SALIDA PUENTE RIO FONCE","dm":"90 MM","m":"SAN GIL","z":"2"},{"c":"T12","s":"VILLA DEL ROSARIO","d":"CR 17 CON AVDA GOMEZ SILVA ESQUINA COCA COLA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T13","s":"VILLA DEL ROSARIO","d":"CR 17 ENTRE CL 29 Y 30 FRENTE AL NOGAL","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T24","s":"FAGUD","d":"CL 12 # 18-25 ESQUINA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T32","s":"CARLOS MARTINEZ","d":"CL 16 # 6-73","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T33","s":"CARLOS MARTINEZ","d":"CL 16 # 6-73 COSTADO DE LA CR 7","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T39","s":"LA PLAYA","d":"CR 12 CON CL 10 ESQUINA COOP CAFICULTURES DEL SUR","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T41","s":"SAGRADA FAMILIA","d":"CR 12 CON CL 10 ESQUINA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T43","s":"FATIMA","d":"CL 7 # 7-12 ESQUINA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T45","s":"FATIMA","d":"CL 7 # 7-12 ESQUINA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T49","s":"PABLO VI","d":"CR 5 # 6A-32 ESQUINA","dm":"1\"","m":"SAN GIL","z":"2"},{"c":"T50","s":"RAGONESSI","d":"CR 9 CON CL 4-08 ESQUINA","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T52","s":"RAGONESSI","d":"CR 9 CON CL 4-08 ESQUINA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T55","s":"EL POBLADO","d":"CL 2 CON CR 9 CRUZANDO LA CL FRENTE AL CLUB DE LEONES","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T56","s":"ENTRADA VIA HACIA EL AEROPUERTO","d":"FRENTE ACUASAN CR 2 CON CL 10 ESQUI VIA ACCESO ALCOLEGIO SANTA CRUZ","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T59","s":"VIA VALLE DE SAN JOSE ENTRADA BARRIO PROVIVIENDA","d":"VIA VALL E DE SAN JOSE ENTRADA BARRIO PROVIVIENDA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T60","s":"VIA VALLE DE SAN JOSE ENTRADA BARRIO PROVIVIENDA","d":"VIA VALL E DE SAN JOSE ENTRADA BARRIO PROVIVIENDA","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T66","s":"VILLA DEL ROSARIO","d":"CR 14A CL 29 ESQUINA","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"P78","s":"ALMENDROS","d":"CR 2 CLL 10 ESQUINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P71","s":"VILLA LAURA","d":"CR6 # CL 21B-36","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P73","s":"VEREDA MONTECITOS-ESCUELA","d":"ESCUELA","dm":"1\"","m":"SAN GIL","z":"2"},{"c":"P74","s":"VEREDA MONTECITOS ALTO","d":"3 ESQUINAS","dm":"1\"","m":"SAN GIL","z":"2"},{"c":"P75","s":"METROS ABAJO, ESCUELA LAS JOYAS","d":"ESCUELA CHAPALA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P76","s":"SAN MARTIN","d":"CR 15A CON CL 21 EDIFICIO MADOS","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P77","s":"VDA ALMENDROS 1","d":"ANTES PLACA HUELLA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P81","s":"ENTRADA A PEDRO FERMIN","d":"ENTRADA A PEDRO FERMIN","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P82","s":"LA PLAYA","d":"CR 12 CON CL 10 ESQUINA COOP CAFICULTURES DEL SUR","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P84","s":"BELLA ISLA","d":"BALCONES DE BELLA ISLA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"P87","s":"ALTOS DE LA COLINA","d":"ENTRADA ALTOS DE LA COLINA","dm":"3/4\"","m":"SAN GIL","z":"2"},{"c":"T70","s":"VILLA LAURA","d":"VILLA LAURA ESQUINA","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T84","s":"ESTACION LA Y","d":"ERN LA YE (TRONCAL SALIDA VILLANUEVA)","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T83","s":"LA HOJA DE TABACO","d":"PUENTE VIA NACIONAL","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T85","s":"ESTACION LA Y","d":"ERN LA Y (TRONCAL SALIDA CURITI)","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"T86","s":"ESTACION LA Y","d":"ERN LA Y (ENTRADA ESTACION)","dm":"90 MM","m":"SAN GIL","z":"2"},{"c":"T79","s":"ENTRADA VIA HACIA EL AEROPUERTO","d":"FRENTE ACUASAN CR 2 CON CL 10 ESQUI VIA ACCESO ALCOLEGIO SANTA CRUZ","dm":"2\"","m":"SAN GIL","z":"2"},{"c":"T87","s":"BARRIO NUEVA BAEZA","d":"CR19 VIA LA VILLA- JOSE ANTONIO GALAN","dm":"3\"","m":"SAN GIL","z":"2"},{"c":"P01","s":"PINCHOTE","d":"CALLE 4 CON CRA 6B SALIDA AL SOCORRO PINCHOTE","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P02","s":"PINCHOTE","d":"CALLE 4 # 5-87 ESQUINA PINCHOTE","dm":"1\"","m":"PINCHOTE","z":"2"},{"c":"P03","s":"ENTRADA VEREDA CAPELLANIA","d":"VRA CAPELLANIA","dm":"1\"","m":"PINCHOTE","z":"2"},{"c":"P04","s":"PINCHOTE","d":"CALLE 3A # 6C- ESQUINA","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P05","s":"LLEGANDO AL COLEGIO","d":"CALLE 4# 3-06 ESQUINA","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P06","s":"PINCHOTE","d":"CARRERA 3 CON CL 4 ESQUINA PARES PINCHOTE","dm":"1\"","m":"PINCHOTE","z":"2"},{"c":"P07","s":"PINCHOTE","d":"CALLE 4 # 2- PAR CON CR 1 ESQUINA VIA SAN GIL","dm":"1\"","m":"PINCHOTE","z":"2"},{"c":"P09","s":"SALIDA PINCHOTE HACIA ERM PINCHOTE","d":"SALIDA PINCHOTE HACIA ERM PINCHOTE","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P10","s":"VIA SAN GIL PINCHOTE","d":"VIA SAN GIL PINCHOTE","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P11","s":"PINCHOTE","d":"ENTRADA CAJASAN","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P12","s":"PINCHOTE","d":"CONDOMINIO CAPELLANIA","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P13","s":"PINCHOTE","d":"DENTRO DE CAJASAN","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P14","s":"PINCHOTE","d":"DENTRO DE CAJASAN","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"P15","s":"PINCHOTE","d":"ENTRADA SANTA MARIA CAMPESTRE","dm":"3/4\"","m":"PINCHOTE","z":"2"},{"c":"T01","s":"PINCHOTE","d":"CALLE 3A # 6C- ESQUINA","dm":"2\"","m":"PINCHOTE","z":"2"},{"c":"T02","s":"ENTRADA A PINCHOTE","d":"ENTRADA A PINCHOTE","dm":"160 MM","m":"PINCHOTE","z":"2"},{"c":"T04","s":"PINCHOTE","d":"ESTACION PINCHOTE","dm":"2\"","m":"PINCHOTE","z":"2"},{"c":"T05","s":"PINCHOTE","d":"ESTACION","dm":"160 MM","m":"PINCHOTE","z":"2"},{"c":"P08","s":"PINCHOTE","d":"VÍA SOCORRO A PINCHOTE","dm":"1\"","m":"ZONA 2","z":"2"},{"c":"T01","s":"PINCHOTE","d":"VÍA SOCORRO A PINCHOTE","dm":"1\"","m":"ZONA 2","z":"2"},{"c":"P89","s":"FRENTE A UNISANGIL","d":"VÍA SAN GIL CHARALA","dm":"3/4\"","m":"ZONA 2","z":"2"},{"c":"P90","s":"BARRIO NUEVA BAEZA","d":"CR19 VIA LA VILLA- JOSE ANTONIO GALAN","dm":"3/4\"","m":"ZONA 2","z":"2"},{"c":"P91","s":"TORRES DEL CASTILLO(FRENTE A FRESCA LECHE)","d":"VIA SAN GIL VALLE DE SAN JOSE (MARGENIZQUIERO)","dm":"3/4\"","m":"ZONA 2","z":"2"},{"c":"P68","s":"FRENTE A RESTAURANTE SALAS","d":"VIA SAN GIL CHARALA","dm":"3/4\"","m":"ZONA 2","z":"2"},{"c":"T14","s":"FRENTE AL RESTAURANTE SALAS","d":"VIA SAN GIL CHARALA","dm":"2\"","m":"ZONA 2","z":"2"},{"c":"T88","s":"TORRES DEL CASTILLO(FRENTE A FRESCA LECHE)","d":"VIA SAN GIL VALLE DE SAN JOSE (MARGENIZQUIERO)","dm":"2\"","m":"ZONA 2","z":"2"},{"c":"P13","s":"TORRES DEL CASTILLO","d":"GLORIETA TORRES DEL CASTILLO","dm":"3/4\"","m":"ZONA 2","z":"2"},{"c":"P09","s":"JOSE ANTONIO GALAN","d":"CR 16 #7 -21","dm":"3/4\"","m":"ZONA 2","z":"2"},{"c":"P01","s":"DIAMANTE","d":"AVENIDA 14 # 9 - 74","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P02","s":"PRIMERO DE MAYO","d":"CR 6 ENTRE CLL 24 Y 25 ESQUINA 24 PAR","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P03","s":"VDA ALTO DE LA CRUZ","d":"ALTOS DE LA CRUZ VIA SOCORRO PINCHOTE","dm":"1\"","m":"SOCORRO","z":"1"},{"c":"P05","s":"BELLAVISTA","d":"CR 11A # 20 - 03","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P08","s":"LA JABONCILLA","d":"CLL 19 # 11 - 73 ESQUINA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P09","s":"URB ESMERALDA II","d":"CR 11 # 18 - 18","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P12","s":"CENTRO","d":"CR 12 # 15 - 45","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P13","s":"JOSE A MORALES","d":"CR 8 CON CLL 17 DIAGONAL A LA CLL 17 # 8 - 05","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P14","s":"SANTA BARBARA","d":"CR 8 ENTRE CLL 16 Y 15 COSTADO CLL 15 # 7 - 66","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P15","s":"JOSE A MORALES","d":"CLL 15 # 6 - 60","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P16","s":"CONVENTO","d":"CLL 14 CON CR 5 ESQUINA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P17","s":"ALTOS DE LA CRUZ","d":"CL 13 CON CR 2","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P18","s":"CONVENTO","d":"CR 12A # 8 - 05","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P19","s":"CENTRO MONASTERIO","d":"CR 13 # 12 - 03","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P20","s":"CHIQUINQUIRA","d":"CR 16 # 11 - 48","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P21","s":"COMUNEROS","d":"CR 17 # 9 - 03 ESQUINA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P23","s":"CHIQUINQUIRA","d":"CR 12 ENTRE CLL 8 Y 9 IMPARES MITAD DE LA CUADRA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P24","s":"URB VILLA EMMANUEL","d":"CR 8 # 10 - 46","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P25","s":"FATIMA","d":"CR 8 ENTRE CLL 9A Y CLL 10 MITAD IMPARES","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P26","s":"FATIMA","d":"CR 8 CON CLL 8A ESQUINA IMPAR","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P33","s":"UNIVERSITARIO","d":"CLL 6 ENTRE CR 13 Y 14 # 22","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P36","s":"NUEVA FERIA","d":"CR 15 # 4 - 21 ESQUINA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P37","s":"16 DE MARZO","d":"CLL 5 # 8 - 82","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P38","s":"SAN RAFAEL","d":"CR 8 CON CLL 5","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P43","s":"SAN LUIS","d":"CR 15 CON CLL 1 SUR ESQUINA","dm":"1\"","m":"SOCORRO","z":"1"},{"c":"P44","s":"EL BOSQUE","d":"CLL 5A # 6 - 03","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P45","s":"URB PUERTA EL GOLPE","d":"CR 7 CON CLL 6 SUR ESQUINA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P46","s":"VILLA MERCEDES","d":"CLL 9 SUR # 7 - 04","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P47","s":"URB VILLA DEL PRADO","d":"CR 7 CON CLL 9A SUR ESQUINA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P48","s":"PUEBLITO VIEJO","d":"ENTRADA A PUEBLITO VIEJO","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P49","s":"DIAMANTE","d":"CR 11 # 20 - 67","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P53","s":"ACACIAS","d":"DIAGONAL PARQUEADERO DE AMBULANCIAS HOSPITAL","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P55","s":"SAN VICTORINO","d":"CR 16 CON CLL 16 SAN VICTORINO","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P56","s":"LOMA LINDA","d":"FRENTE CONJUNTO LOMA LINDA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P59","s":"VDA CARAOTA","d":"VDA CARAOTA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"P64","s":"LOMA LINDA ETAPA 2","d":"AL LADO DEL DISIPADOR A 2MTS APROX DE POSTA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"T04","s":"VDA ALTO DE LA CRUZ","d":"AVENIDA 14 ENTRADA PUENTE GARCÍA","dm":"2\"","m":"SOCORRO","z":"1"},{"c":"T06","s":"LA JABONCILLA","d":"CR 12 # 17 - 57","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T07","s":"LA JABONCILLA","d":"CLL 18 # 12 - 07","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T10","s":"URB CRISTALES","d":"CLL 19 CON CR 11 ESQUINA","dm":"160 MM","m":"SOCORRO","z":"1"},{"c":"T11","s":"URB CRISTALES","d":"CLL 19 CON CR 11 ESQUINA","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T22","s":"COMUNEROS","d":"CR 17 # 9 - 03 ESQUINA","dm":"1\"","m":"SOCORRO","z":"1"},{"c":"T27","s":"16 DE MARZO","d":"CR 8 CON CLL 7 SALIDA PASO QUEBRADA LA GUAYACANA","dm":"160 MM","m":"SOCORRO","z":"1"},{"c":"T28","s":"16 DE MARZO","d":"CR 8 CON CLL 7 ENTRADA QUEBRADA LA GUAYACANA","dm":"160 MM","m":"SOCORRO","z":"1"},{"c":"T29","s":"16 DE MARZO","d":"CR 8 CON CLL 7 ENTRADA PASO QUEBRADA LA GUAYACANA","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T30","s":"16 DE MARZO","d":"CR 8 CON CLL 7 SALIDA PASO QUEBRADA LA GUAYACANA","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T31","s":"UNIVERSITARIO","d":"CR 12 ENTRE CLL 5 ESQUINA","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T34","s":"NUEVA FERIA","d":"CLL 6 # 15 - 10 ESQUINA","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T35","s":"NUEVA FERIA","d":"COSTADO CLL 6 # 15 - 17","dm":"1\"","m":"SOCORRO","z":"1"},{"c":"T39","s":"16 DE MARZO","d":"CLL 5 # 8 - 04 COSTADO","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T40","s":"16 DE MARZO","d":"CLL 5 # 8 - 04 ESQUINA","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T41","s":"SAN RAFAEL","d":"CR 8 CON CL 5 ESTE","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T42","s":"ALTOS DE LA CRUZ","d":"CL 13 CON CR 2 TRONCAL","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T57","s":"ESTACIÓN DESCOMPRESORA SOCORRO","d":"ESTACIÓN DESCOMPRESORA SOCORRO","dm":"160 MM","m":"SOCORRO","z":"1"},{"c":"T58","s":"ESTACIÓN DESCOMPRESORA SOCORRO","d":"ESTACIÓN DESCOMPRESORA SOCORRO","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T61","s":"PUENTE GARCIA","d":"ALTOS DE LA CRUZ AVDA 14 CON CR 6 ESQUINA","dm":"160 MM","m":"SOCORRO","z":"1"},{"c":"P62","s":"LA FLORESTA","d":"ANILLADO LA FLORESTA","dm":"3/4\"","m":"SOCORRO","z":"1"},{"c":"T60","s":"ALTOS DE LA CRUZ","d":"ALTOS DE LA CRUZ VIA SOCORRO PINCHOTE","dm":"160 MM","m":"SOCORRO","z":"1"},{"c":"T09","s":"PASO ELEVADO LA HONDA","d":"SOCORRO A PARAMO","dm":"3\"","m":"SOCORRO","z":"1"},{"c":"T65","s":"TRONCAL DE LA FLORESTA","d":"ENTRADA URBANIZACION LA FLORESTA","dm":"2\"","m":"SOCORRO","z":"1"}],"OCAÑA":[{"c":"P103","s":"EL CAMINO","d":"MIRADORES DE LA FLORIDA","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P112","s":"NUEVA MADRID","d":"KDX 383 - 320 AV. CIRCUNVALAR","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P113","s":"NUEVA MADRID","d":"KDX 383 - 320 AV. CIRCUNVALAR","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P116","s":"LA PALMITA","d":"CR 10A CON CLL 15 ESQUINA","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"T27","s":"SAN ANTONIO","d":"KDX 015 - 320","dm":"1\"","m":"OCAÑA","z":"1"},{"c":"P111","s":"EL CARBON","d":"KDX 336 - 360","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P114","s":"EL CAMINO","d":"CR 7 CON CLL 22A ESQUINA","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P117","s":"LA PIÑUELA","d":"KDX 032 - 280 FRENTE A CS # 15 - 280","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P118","s":"CIUDADELA DEPORTIVA","d":"AV. CIRCUNVALAR ENTRADA A CIUDADELA DEPORTIVA","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P001","s":"NUEVA MADRID","d":"FRENTE A ESTADERO BOYACÁ - ACOLSURE","dm":"1\"","m":"OCAÑA","z":"1"},{"c":"P002","s":"EL CARBON","d":"KDX 337 - 280","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P003","s":"TABACHINES","d":"ENTRADA TABACHINES","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P004","s":"EL CARBON","d":"CR 7 # 29 - 60","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P005","s":"EL CARBON","d":"DIAGONAL ALTOS DE TAMARA","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P006","s":"LOS ALMENDROS","d":"KDX 203 - 200","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P007","s":"EL RAMAL","d":"KDX 010 - 760","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P008","s":"EL BAMBO","d":"\"Y\" EL RAMAL - BAMBO","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P009","s":"EL BAMBO","d":"\"Y\" EL RAMAL - BAMBO","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P010","s":"LA PALMITA","d":"CLL 14 # 10 - 26","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P011","s":"EL CARRETERO","d":"CR 9A # 12 - 51","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P012","s":"TACALOA","d":"CR 13 # 13 - 159","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P013","s":"EL PEÑON","d":"CLL 12A # 23 - 08","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P014","s":"LAS LLANADAS","d":"CLL 11 # 25 - 16","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P015","s":"LAS LLANADAS","d":"CLL 11 # 24 - 79","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P016","s":"LOS COMUNEROS","d":"KDX 091 - 150","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P022","s":"EL CARRETERO","d":"CLL 12 # 9 - 48","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P023","s":"SANTA LUCIA","d":"KDX 039 - 260","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P024","s":"CIUDADELA DEPORTIVA","d":"KDX 850 - 200","dm":"1\"","m":"OCAÑA","z":"1"},{"c":"P027","s":"LA POPA","d":"CR 19 # 19 - 04","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P028","s":"CRISTO REY","d":"CR 17A # 15 - 30","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P029","s":"BRUSELAS","d":"KDX 365 - 640","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P030","s":"LA COLINA","d":"CLL 18 # 22 - 52","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"T37","s":"BELLA TERRA","d":"BELLA TERRA ENTRADA AL SECTOR","dm":"3\"","m":"OCAÑA","z":"1"},{"c":"T25","s":"VILLA MARGARITA","d":"KDX 224 - 600 ENTRADA VILLA MARGARITA","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T26","s":"CARRETERO","d":"CLL 12 CON CR 9 ESQUINA","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T28","s":"NUEVA MADRID","d":"FRENTE A ESTADERO BOYACÁ","dm":"3\"","m":"OCAÑA","z":"1"},{"c":"T01","s":"NUEVA MADRID","d":"FRENTE A ESTADERO BOYACÁ - ACOLSURE","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T02","s":"EL CARBON","d":"DIAGONAL ALTOS DE TAMARA","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T03","s":"EL CARBON","d":"DIAGONAL ALTOS DE TAMARA","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T04","s":"SAN ANTONIO","d":"CR 11 # 15 - 589","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T05","s":"LA PIÑUELA","d":"CR 11 # 15 - 253","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T06","s":"LOS COMUNEROS","d":"KDX 091 - 120","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"T07","s":"BRUSELAS","d":"KDX 224 - 600","dm":"2\"","m":"OCAÑA","z":"1"},{"c":"P141","s":"CLUB STAR ALGODONAL","d":"ALGODONAL ENTRADA CONJUNTO STAR CLUB","dm":"3/4\"","m":"OCAÑA","z":"1"},{"c":"P144","s":"BELLA TERRA","d":"BELLA TERRA ENTRADA AL BARRIO","dm":"1\"","m":"OCAÑA","z":"1"},{"c":"P146","s":"TIERRA SANTA","d":"ENTRADA BARRIO TIERRA SANTA","dm":"1\"","m":"OCAÑA","z":"1"},{"c":"T54","s":"EL PEÑON","d":"AV # 17-45","dm":"","m":"OCAÑA","z":"1"},{"c":"T39","s":"TULIPANES","d":"TULIPANES CLL 2 # 29B - 40","dm":"2\"","m":"OCAÑA","z":"2"},{"c":"P106","s":"LAS DELICIAS","d":"CR 10 # 4 - 43","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P107","s":"URB. ALAMEDA","d":"CLL 2 DIAGONAL A LA CS # 16 - 52","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P108","s":"JUNIN","d":"KDX 105 - 620 FRENTE A PUENTE JUNIN","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"T22","s":"BELLAVISTA","d":"CLL 2 CON CR 27A PUENTE EL PANCHE","dm":"6\"","m":"OCAÑA","z":"2"},{"c":"T23","s":"LOS ACASIOS","d":"RETORNO HACIA PRADOS DEL LAGO","dm":"2\"","m":"OCAÑA","z":"2"},{"c":"T24","s":"LOS ACACIOS","d":"CR 33 PASO ELEVADO CERCHADO","dm":"2\"","m":"OCAÑA","z":"2"},{"c":"P109","s":"MONTELAGO","d":"KDX 236 - 240 MONTELAGO ETAPA II ESQUINA","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P110","s":"URBANIZACIÓN CARACOLI","d":"ENTRADA URBANIZACIÓN CARACOLÍ","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P034","s":"LOS LAGOS","d":"CLL 2 # 27A - 17 FRENTE LOS LAGOS","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P035","s":"LOS LAGOS","d":"CLL 2 # 27A - 17 FRENTE LOS LAGOS","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P047","s":"ACACIAS","d":"ENTRADA LAS ACACIAS","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P051","s":"EL PRADO","d":"LA TRAMPA ESQUINA FRENTE AL PALACIO DEL SABOR","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P052","s":"EL PRADO","d":"CLL 7A # 30 - 23 AV. FRANCISCO FERNÁNDEZ CONTRERAS","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P067","s":"LA LIBERTAD","d":"CLL 2 # 16B - 52","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P068","s":"LA LIBERTAD","d":"CLL 2 # 16B - 52","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P069","s":"LA ESMERALDA","d":"KDX 316 - 100","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P070","s":"LA ESMERALDA","d":"KDX 316 - 100","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P074","s":"VILLA CAROLINA","d":"CR 10 # 4 - 12","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P077","s":"ALAMEDA","d":"CLL 2 CON CR 16 ESQUINA","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P078","s":"ALAMEDA","d":"CLL 2 CON CR 16 ESQUINA","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P084","s":"CAMILO TORRES","d":"CR 24A # 2D - 36","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P085","s":"MARABEL","d":"CLL 4 # 25 - 03","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P086","s":"CAMILO TORRES","d":"CR 25 # 2C - 32","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P087","s":"CAMILO TORRES","d":"CLL 3 # 25A - 25","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P091","s":"IV CENTENARIO","d":"CLL 2B # 25A - 47","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P092","s":"IV CENTENARIO","d":"CLL 2B # 26 - 05","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"P094","s":"PUEBLO NUEVO","d":"ENTRADA A ERM PUEBLO NUEVO","dm":"3/4\"","m":"OCAÑA","z":"2"},{"c":"T11","s":"LAGOS I ETAPA","d":"LAGOS I ETAPA DESPUÉS DEL PUENTE LA TRAMPA","dm":"3\"","m":"OCAÑA","z":"2"},{"c":"T12","s":"LAGOS I ETAPA","d":"LAGOS I ETAPA ANTES DEL PUENTE LA TRAMPA","dm":"3\"","m":"OCAÑA","z":"2"},{"c":"T15","s":"BELLAVISTA-LANDIA","d":"CLL 2 # 25A - 02","dm":"6\"","m":"OCAÑA","z":"2"},{"c":"T18","s":"EDS AGUA DE LA VIRGEN","d":"DIAGONAL EDS AGUA DE LA VIRGEN","dm":"6\"","m":"OCAÑA","z":"2"},{"c":"T19","s":"EDS AGUA DE LA VIRGEN","d":"DIAGONAL EDS AGUA DE LA VIRGEN","dm":"6\"","m":"OCAÑA","z":"2"},{"c":"T35","s":"EDS AGUA DE LA VIRGEN","d":"CLL 2 CON CR 10 DIAGONAL AGUA DE LA VIRGEN","dm":"110 MM","m":"OCAÑA","z":"2"}]};
  var ANDENES = ['CONCRETO', 'TERRENO NATURAL', 'TABLETA', 'CERÁMICA', 'ASFALTO', 'ADOQUÍN'];
  var CAUSAS = ['NO TIENE PERMISO', 'USUARIO MANIFIESTA DESCONOCIMIENTO DE LA ACTIVIDAD', 'NIEGA ACCESO AL PREDIO', 'ADMINISTRACIÓN NO PERMITE INGRESO', 'USUARIO REPROGRAMA ATENCIÓN', 'NO HAY QUIEN ATIENDA (NADIE ABRE)'];
  var VF_PREF = 'IMPEDIMENTO - SIN ACCESO AL SITIO: ';
  var PRUEBA = window.MODO_PRUEBA === true;
  var VALIDANDO = false;

  /* ---------- Modo prueba: no guarda nada ---------- */
  if (PRUEBA) {
    var runReal = run;
    window.run = function (fn) {
      if (fn === 'appGuardar') {
        if (!window._mjEnviando) return Promise.reject(new Error('prueba: la cola no se envía'));
        window._mjEnviando = false;
        var d = arguments[1]; window.ULTIMO_ENVIO = d;
        console.log('[PRUEBA] reporte NO enviado', JSON.stringify(d.v));
        return Promise.resolve({ ok: true, rf: 'PRUEBA (no se guardó)' });
      }
      return runReal.apply(null, arguments);
    };
    window.enviarCola = function () {};
    var b = document.createElement('div');
    b.textContent = 'MODO PRUEBA – nada de lo que envíes se guarda';
    b.style.cssText = 'position:relative;z-index:5;background:#c62828;color:#fff;text-align:center;font:600 13px system-ui;padding:6px';
    document.body.insertBefore(b, document.body.firstChild);
  }

  /* ---------- Informes: un informe por municipio ---------- */
  var MJ_MUN = 'FLORIDABLANCA';
  var runBase = run;
  window.run = function (fn) {
    var args = [].slice.call(arguments);
    if (fn === 'appInformeVivo' && args.length === 2) args.push(MJ_MUN);
    if (fn === 'appInforme' && args.length === 4) args.push(MJ_MUN);
    return runBase.apply(null, args);
  };
  window.mjMunInf = function (m, el) {
    MJ_MUN = m;
    [].forEach.call(document.querySelectorAll('#mj_muninf button'), function (b) { b.classList.toggle('sel', b === el); });
    var msg = $('inf-msg'); if (msg) msg.innerHTML = '';
  };
  var informesOrig = informes; window.informes = function () {
    var r = informesOrig.apply(this, arguments);
    var t = document.querySelector('#app .tarjeta');
    if (t && !$('mj_muninf')) {
      var d = document.createElement('div'); d.className = 'tarjeta';
      d.innerHTML = '<h2>Municipio</h2><p class="sub">Cada municipio tiene su propio informe.</p><div class="chips" id="mj_muninf" style="margin-top:12px">' +
        ['FLORIDABLANCA', 'GUANENTA', 'OCAÑA'].map(function (m) { return '<button type="button" style="font-size:12px;letter-spacing:0;padding-left:4px;padding-right:4px;min-width:0"' + (m === MJ_MUN ? ' class="sel"' : '') + ' onclick="mjMunInf(\'' + m + '\', this)">' + m + '</button>'; }).join('') + '</div>';
      d.style.marginTop = t.style.marginTop; t.style.marginTop = ''; t.parentNode.insertBefore(d, t);
    }
    return r;
  };

  /* ---------- Ajustes a los campos que manda el servidor ---------- */
  function catMun() { return CAT[String(E.v.municipio || '').toUpperCase()] || null; }
  function patchCFG() {
    if (!CFG || CFG._mejoras) return; CFG._mejoras = true;
    (CFG.extras || []).forEach(function (x) { if (!CFG.tipos.some(function (t) { return t.k === x.k; })) CFG.tipos.push(x); });
    CFG.tipos.forEach(function (t) {
      t.campos = t.campos.map(function (c) {
        if (c[0] === 'anden') return ['anden', 'Andén', 'opciones', ANDENES];
        return c;
      });
      if (t.k === 'POLI') {
        var i = t.campos.map(function (c) { return c[0]; }).indexOf('diametro');
        t.campos.splice(i < 0 ? 0 : i, 0, ['encontrada', '¿Se encontró la válvula?', 'opciones', ['SI', 'NO']]);
        t.campos.forEach(function (c) {
          if (c[0] === 'diametro') {
            Object.keys(CAT).forEach(function (m) { CAT[m].forEach(function (x) { if (x.dm && c[3].indexOf(x.dm) < 0) c[3].push(x.dm); }); });
          }
        });
      }
      if (t.k === 'JORN') {
        t.campos = t.campos.map(function (c) { return c[0] === 'obs' ? ['obs', 'Observaciones (opcional)', 'parrafo'] : c; });
      }
      if (t.k === 'ANOM') {
        var j = t.campos.map(function (c) { return c[0]; }).indexOf('descripcion');
        t.campos.splice(j < 0 ? 0 : j, 0, ['tiporep', 'Tipo de reporte', 'opciones', ['ANOMALÍA', 'VISITA FALLIDA']],
          ['causa', 'Causa de la visita fallida', 'opciones', CAUSAS], ['detalle', 'Detalle (opcional)', 'parrafo']);
      }
    });
  }
  var inicioOrig = inicio; window.inicio = function () { patchCFG(); return inicioOrig.apply(this, arguments); };
  var abrirOrig = abrir; window.abrir = function (k) {
    patchCFG(); var r = abrirOrig.apply(this, arguments);
    if (r && k === 'ANOM' && !E.v.tiporep) { E.v.tiporep = 'ANOMALÍA'; pintar(); }
    return r;
  };

  GRUPO_UBIC.push('tiporep');
  /* ---------- Fin de jornada (metros del odómetro) ---------- */
  ICONOS.JORN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 18a8 8 0 1 1 16 0"/><path d="m12 18 4-5"/><path d="M3 21h18"/></svg>';
  DESC.JORN = 'Metros recorridos del día';
  /* ---------- Qué campos se muestran según lo elegido ---------- */
  var OPCIONALES = ['detalle'];
  function opcional(k) { return OPCIONALES.indexOf(k) >= 0 || (E.tipo === 'JORN' && k === 'obs'); }
  var pasosOrig = pasos; window.pasos = function () {
    var ps = pasosOrig.apply(this, arguments);
    if (E.tipo === 'JORN') {
      var cj = tipoActual().campos.filter(function (c) { return ['municipio', 'metros', 'obs'].indexOf(c[0]) >= 0 && !(VALIDANDO && c[0] === 'obs'); });
      return [{ n: 'Metros', c: cj }, { n: 'Enviar', c: [] }];
    }
    ps.forEach(function (p) {
      if (E.tipo === 'JORN' && p.n === 'Hallazgo') p.n = 'Odómetro';
      p.c = p.c.filter(function (c) {
        var k = c[0];
        if (E.tipo === 'ANOM') {
          var vf = E.v.tiporep === 'VISITA FALLIDA';
          if (!vf && (k === 'causa' || k === 'detalle')) return false;
          if (vf && (k === 'descripcion' || k === 'mz')) return false;
        }
        if (VALIDANDO && opcional(k)) return false;
        if (E.tipo === 'POLI' && E.v.encontrada === 'NO' && ['accion', 'estado', 'pintada', 'marcada'].indexOf(k) >= 0) return false;
        return true;
      });
      if (p.n === 'Ubicación') {
        var pri = ['tiporep', 'municipio', 'idvalvula'];
        p.c.sort(function (a, b) { var ia = pri.indexOf(a[0]), ib = pri.indexOf(b[0]); return (ia < 0 ? 9 : ia) - (ib < 0 ? 9 : ib); });
      }
    });
    return ps;
  };

  /* ---------- Campo ID válvula con lista ---------- */
  var campoHtmlOrig = campoHtml; window.campoHtml = function (c) {
    var k = c[0];
    if (k === 'anden' && E.v.encontrada === 'NO') c = [c[0], 'Andén donde debía estar la válvula', c[2], c[3]];
    if (k === 'sector' && catBarrio()) {
      return campoHtmlOrig(c).replace('<input ', '<input oninput="mjBarrio(this.value)" ').replace('<p class="error">', '<div id="mj_bar" style="display:grid;gap:6px;margin-top:6px"></div><p class="error">');
    }
    if (k !== 'idvalvula') return campoHtmlOrig(c);
    var v = E.v.idvalvula || '', cat = catMun();
    if (!cat || E.libre) {
      return '<div class="campo"><label for="f_idvalvula">ID válvula</label><input id="f_idvalvula" data-k="idvalvula" type="text" value="' + esc(v) + '" placeholder="Ej: P0404B, T111" autocomplete="off" autocorrect="off" spellcheck="false" style="text-transform:uppercase">' +
        '<div class="chips" style="margin-top:8px"><button type="button" onclick="mjSinCodigo()">La válvula no tiene código</button>' + (cat ? '<button type="button" onclick="mjLista()">Buscar en el listado</button>' : '') + '</div>' +
        '<p class="sub" style="margin-top:6px">Empieza por P o T, seguido del número. Ej: P0622, T040A.</p><p class="error"></p></div>';
    }
    var sel = cat.filter(function (x) { return x.c === v && x.m === E.mjMun; })[0];
    return '<div class="campo" data-k="idvalvula"><label for="mj_buscar">ID válvula <span class="opc">(busca por código, barrio o dirección)</span></label>' +
      (sel ? '<div class="ubic" style="cursor:default"><div><b>' + esc(sel.c) + ' · ' + esc(sel.m) + '</b><small>' + esc(sel.s) + ' – ' + esc(sel.d) + ' – ' + esc(sel.dm) + '</small></div></div>' : '') +
      '<input id="mj_buscar" type="search" placeholder="Ej: P40, Ragonessi, Cr 7" oninput="mjFiltrar(this.value)" autocomplete="off" autocorrect="off" spellcheck="false">' +
      '<div id="mj_res" style="display:grid;gap:6px;margin-top:8px"></div>' +
      '<div class="chips" style="margin-top:8px"><button type="button" onclick="mjLibre()">No está en el listado</button><button type="button" onclick="mjSinCodigo()">La válvula no tiene código</button></div>' +
      '<p class="error"></p></div>';
  };
  function norm(s) { return String(s || '').toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Z0-9]/g, ''); }
  window.mjFiltrar = function (q) {
    var cat = catMun(), box = $('mj_res'); if (!cat || !box) return;
    var n = norm(q); if (!n) { box.innerHTML = ''; return; }
    var r = cat.filter(function (x) { return norm(x.c).indexOf(n) === 0 || norm(x.s).indexOf(n) >= 0 || norm(x.d).indexOf(n) >= 0; }).slice(0, 8);
    box.innerHTML = r.length ? r.map(function (x) {
      var i = cat.indexOf(x);
      return '<button type="button" class="btn sec" style="text-align:left;padding:10px 12px" onclick="mjElegir(' + i + ')"><b>' + esc(x.c) + '</b> · ' + esc(x.m) + '<br><small>' + esc(x.s) + ' – ' + esc(x.d) + ' – ' + esc(x.dm) + '</small></button>';
    }).join('') : '<p class="sub">No aparece. Si no está en el listado, toca "No está en el listado".</p>';
  };
  window.mjElegir = function (i) {
    var x = catMun()[i]; leerCampos();
    E.v.idvalvula = x.c; E.v.sector = x.s; E.v.direccion = x.d; E.v.diametro = x.dm; if (x.z && ('zona' in E.v || tipoActual().campos.some(function (c) { return c[0] === 'zona'; }))) E.v.zona = x.z;
    E.mjMun = x.m; E.libre = false; pintar(); toast('Datos de ' + x.c + ' cargados del listado');
  };
  window.mjLibre = function () { leerCampos(); E.libre = true; E.mjMun = null; pintar(); var f = $('f_idvalvula'); if (f) f.focus(); };
  window.mjLista = function () { leerCampos(); E.libre = false; pintar(); };
  window.mjSinCodigo = function () { leerCampos(); E.libre = true; E.mjMun = null; E.v.idvalvula = 'SIN CÓDIGO'; pintar(); };

  /* ---------- Barrio con sugerencias del listado ---------- */
  function catBarrio() {
    var c = catMun(); if (c) return c;
    if (tipoActual().campos.some(function (x) { return x[0] === 'municipio'; })) return null;
    var t = []; Object.keys(CAT).forEach(function (m) { t = t.concat(CAT[m]); }); return t;
  }
  window.mjBarrio = function (q) {
    var cat = catBarrio(), box = $('mj_bar'); if (!cat || !box) return;
    var n = norm(q), vistos = {}, r = []; if (n.length < 2) { box.innerHTML = ''; return; }
    cat.forEach(function (x) { var key = x.s + '|' + x.m; if (!vistos[key] && norm(x.s).indexOf(n) >= 0) { vistos[key] = 1; r.push(x); } });
    window._mjBar = r.slice(0, 6);
    box.innerHTML = window._mjBar.map(function (x, i) { return '<button type="button" class="btn sec" style="text-align:left;padding:8px 12px" onclick="mjPonBarrio(' + i + ')"><b>' + esc(x.s) + '</b> · ' + esc(x.m) + '</button>'; }).join('');
  };
  window.mjPonBarrio = function (i) { var x = window._mjBar[i], f = $('f_sector'); if (f) f.value = x.s; E.v.sector = x.s; var box = $('mj_bar'); if (box) box.innerHTML = ''; };

  /* ---------- Al elegir opciones ---------- */
  var elegirOrig = elegir; window.elegir = function (k, v, el) {
    elegirOrig.apply(this, arguments);
    if (k === 'municipio') { leerCampos(); if (E.mjMun && E.v.idvalvula) { E.v.idvalvula = ''; E.mjMun = null; } E.libre = false; pintar(); }
    if (k === 'encontrada') {
      leerCampos();
      if (E.v.encontrada === 'NO') {
        E.v.estado = 'MALO'; E.v.accion = 'CRÍTICO'; E.v.pintada = 'NO'; E.v.marcada = 'NO';
        if (!E.v.obs) E.v.obs = 'VÁLVULA NO ENCONTRADA';
        toast('Válvula no encontrada: va como CRÍTICO');
      } else if (E.v.obs === 'VÁLVULA NO ENCONTRADA') E.v.obs = '';
      pintar();
    }
    if (k === 'tiporep') { leerCampos(); pintar(); }
  };

  /* ---------- Lectura de campos ---------- */
  var leerOrig = leerCampos; window.leerCampos = function () {
    leerOrig.apply(this, arguments);
    if (E.v.idvalvula && E.v.idvalvula !== 'SIN CÓDIGO') E.v.idvalvula = String(E.v.idvalvula).toUpperCase().replace(/\s+/g, '');
    if (E.v.medidor) E.v.medidor = String(E.v.medidor).replace(/\s+/g, '');
  };

  /* ---------- Validaciones extra ---------- */
  var MALOS_BARRIO = ['N', 'NA', 'N/A', 'NO', 'NOSE', 'SN', 'S/N', 'X', '-'];
  function extras(p) {
    var ps = pasos(), ks = (ps[p] || { c: [] }).c.map(function (c) { return c[0]; }), m = {};
    if (ks.indexOf('sector') >= 0) {
      var s = String(E.v.sector || '').trim();
      if (s && (s.length < 3 || MALOS_BARRIO.indexOf(norm(s)) >= 0)) m.sector = 'Escribe el nombre del barrio (no "N")';
    }
    if (ks.indexOf('idvalvula') >= 0 && E.v.idvalvula && E.v.idvalvula !== 'SIN CÓDIGO') {
      var cat = catMun();
      if (cat && !E.libre && !cat.some(function (x) { return x.c === E.v.idvalvula; })) m.idvalvula = 'Busca la válvula y tócala en la lista, o toca "No está en el listado"';
      else if (!/^[PT]\d{2,4}[A-Z]?$/.test(E.v.idvalvula)) m.idvalvula = 'Debe empezar por P o T y seguir con el número. Ej: P0622, T040A';
    }
    if (ks.indexOf('medidor') >= 0 && E.v.medidor && !/^\d{4,12}$/.test(E.v.medidor)) m.medidor = 'Un solo medidor y solo números. Si hay otro medidor, envíalo como "Otro reporte cerca"';
    if (E.tipo === 'JORN' && ks.indexOf('metros') >= 0) {
      var mt = String(E.v.metros || '').trim();
      if (!/^\d{1,6}$/.test(mt)) m.metros = 'Solo el número de metros del odómetro, sin puntos (ej: 8489)';
      else if (+mt < 50 || +mt > 60000) m.metros = 'Revisa el número: van los METROS del día (ej: 8489 = 8,4 km)';
    }
    if (ks.indexOf('pv') >= 0 && E.v.pv && !/^\d+([.,]\d+)?$/.test(E.v.pv)) m.pv = 'Solo el número de la lectura (ej: 32)';
    if (ks.indexOf('lat') >= 0 && E.v.lat && E.v.lon) {
      var u = ls('mj_ultcoord');
      if (E.gpsAcc && E.gpsLat === E.v.lat && E.gpsAcc > 25) m.lat = 'GPS impreciso (±' + Math.round(E.gpsAcc) + ' m). Espera unos segundos y toca de nuevo "Usar ubicación del celular"';
      else if (u && u[0] === String(E.v.lat) && u[1] === String(E.v.lon) && !E.mjIgualOk) {
        m.lat = 'Es la misma coordenada del reporte anterior. Toca "Usar ubicación del celular" para tomar la de este punto. Si de verdad es el mismo punto, toca Siguiente otra vez';
        E.mjIgualOk = true;
      }
    }
    return m;
  }
  var validarOrig = validar; window.validar = function (p) {
    if (p == null) p = E.paso;
    if (E.tipo === 'JORN') {
      [].forEach.call(document.querySelectorAll('.campo.con-error'), function (c) { c.classList.remove('con-error'); var e = c.querySelector('.error'); if (e) e.textContent = ''; });
      if (p !== 0) return true;
      var mj = {};
      if (!E.fecha) mj.fecha = 'Campo obligatorio';
      if (!E.v.municipio) mj.municipio = 'Campo obligatorio';
      if (!String(E.v.metros || '').trim()) mj.metros = 'Escribe los metros del recorrido de hoy';
      if (!Object.keys(mj).length) { VALIDANDO = true; try { mj = extras(0); } finally { VALIDANDO = false; } }
      var kj = Object.keys(mj); if (!kj.length) return true;
      kj.forEach(function (k) { marcarError(k, mj[k]); });
      var fj = $('f_' + kj[0]); if (fj) fj.focus();
      toast(mj[kj[0]]); return false;
    }
    VALIDANDO = true; var ok; try { ok = validarOrig(p); } finally { VALIDANDO = false; }
    if (!ok) return false;
    var m = extras(p), ks = Object.keys(m);
    if (!ks.length) return true;
    ks.forEach(function (k) { marcarError(k, m[k]); });
    var f = $('f_' + ks[0]) || $('mj_buscar'); if (f) f.focus();
    toast(m[ks[0]]); return false;
  };

  /* ---------- GPS: guarda la precisión de la lectura ---------- */
  var gpsNuevoOrig = gpsNuevo; window.gpsNuevo = function (forzar) {
    var yo = E;
    gpsNuevoOrig.apply(this, arguments);
    var t = setInterval(function () {
      if (E !== yo) { clearInterval(t); return; }
      if (POS && E.v.lat === POS.latitude.toFixed(6)) { E.gpsAcc = POS.accuracy; E.gpsLat = E.v.lat; E.mjIgualOk = false; clearInterval(t); }
    }, 300);
    setTimeout(function () { clearInterval(t); }, 25000);
  };

  /* ---------- Envío ---------- */
  var enviarOrig = enviar; window.enviar = function () {
    if (E.tipo === 'ANOM' && E.v.tiporep === 'VISITA FALLIDA') {
      E.v.descripcion = VF_PREF + (E.v.causa || '') + (E.v.detalle ? '. ' + String(E.v.detalle).trim().toUpperCase() : '');
      E.v.mz = '';
    }
    if (E.tipo === 'POLI' && E.v.encontrada === 'NO') { E.v.estado = 'MALO'; E.v.accion = 'CRÍTICO'; E.v.pintada = 'NO'; E.v.marcada = 'NO'; }
    if (E.tipo === 'JORN') { if (POS) { E.v.lat = POS.latitude.toFixed(6); E.v.lon = POS.longitude.toFixed(6); } }
    else ls('mj_ultcoord', [String(E.v.lat || ''), String(E.v.lon || '')]);
    window._mjEnviando = true;
    return enviarOrig.apply(this, arguments);
  };
  var fotosOrig = fotosHtml; window.fotosHtml = function () {
    var h = fotosOrig.apply(this, arguments);
    return E.tipo === 'JORN' ? '' : h;
  };
  var pintarOrig = pintar; window.pintar = function () {
    if (E.tipo !== 'JORN') return pintarOrig.apply(this, arguments);
    var ps = pasos(), h = '';
    pintarPasos();
    if (E.paso === 0) {
      h += '<div class="tarjeta"><h2>Fecha</h2><div class="campo"><label for="f_fecha">Fecha del recorrido</label><input id="f_fecha" type="date" value="' + E.fecha + '"><p class="error"></p></div></div>';
      h += '<div class="tarjeta"><h2>Recorrido del día</h2><p class="sub">Escribe los metros que marca el odómetro al terminar la jornada.</p>' + ps[0].c.map(campoHtml).join('') + '</div>';
    } else h += '<div class="tarjeta"><h2>Revisa y envía</h2><div class="resumen">' + resumenHtml() + '</div></div>';
    $('app').innerHTML = '<section class="seccion visible">' + h + '</section>';
    var fm = $('f_metros'); if (fm) { fm.setAttribute('inputmode', 'numeric'); fm.setAttribute('placeholder', 'Ej: 8489'); }
    $('nav').hidden = false;
    $('atras').textContent = E.paso === 0 ? 'Cancelar' : 'Atrás';
    $('siguiente').textContent = E.paso === ps.length - 1 ? 'Enviar reporte' : 'Siguiente';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };
  var exitoOrig = exito; window.exito = function (op, pend, rf) {
    exitoOrig.apply(this, arguments);
    if (E.tipo !== 'JORN') return;
    [].forEach.call(document.querySelectorAll('#app .tarjeta.exito > button, #app .tarjeta.exito > p.sub'), function (el) {
      if (!/inicio\(\)/.test(el.getAttribute('onclick') || '') && !el.querySelector('b')) el.remove();
    });
    var h = document.querySelector('#app .tarjeta.exito h2'); if (h && !pend) h.textContent = 'Metros del día registrados';
  };
  var resumenOrig = resumenHtml; window.resumenHtml = function () {
    if (E.tipo === 'JORN') return resumenOrig.apply(this, arguments).replace(/<div><span>Fotos<\/span>.*?<\/div>$/, '').replace('<span>Metros recorridos (odómetro)</span><b>' + esc(E.v.metros) + '</b>', '<span>Metros recorridos</span><b>' + esc(E.v.metros) + ' m</b>');
    if (E.tipo === 'ANOM' && E.v.tiporep === 'VISITA FALLIDA') E.v.descripcion = VF_PREF + (E.v.causa || '') + (E.v.detalle ? '. ' + String(E.v.detalle).trim().toUpperCase() : '');
    return resumenOrig.apply(this, arguments);
  };
})();
cargar();
