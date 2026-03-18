from typing import Any
from biblioteca import *

# Ejercicio 1

def cantidadDeBarcosDeTamaño(barcos: list[BarcoEnGrilla], tamaño: int) -> int:
    """
    Indica la cantidad de barcos de tamaño "tamaño" en la lista "barcos".

    PRE: sonBarcosVálidos(barcos)

    Args: 
        barcos(list[BarcoEnGrilla]): los barcos de la grilla.
        tamaño(int): el tamaño de los barcos buscados.
    
    Returns:
        int: la cantidad de barcos de tamaño "tamaño" en la lista "barcos".
    """
    cantidadDeBarcosDeTamaño: int = 0
    for barco in barcos:
        if tamañoBarco(barco) == tamaño:
            cantidadDeBarcosDeTamaño += 1
    return cantidadDeBarcosDeTamaño

# Ejercicio 2
def nuevoJuego(
        cantidadDeFilas: int,
        cantidadDeColumnas: int,
        barcosDisponibles: list[Barco]
    ) -> EstadoJuego:
    """
    Crea un nuevo juego utilizando los datos pasados en el input. Entrega como output una tupla EstadoJuego 

    PRE: sonBarcosVálidos(barcos)

    Args: cantidadDeFilas (int), cantidadDeColumnas (int): la cantidad de filas y de columnas ...
          barcosDisponibles (list[Barco]): la lista con los barcos disponibles.

    Returns: una tupla EstadoJuego con las dimensiones(filas x columnas), la lista de barcos disponibles, el turno UNO,
    el tableroLocal(que es una tupla de grillas con las dimensiones pasadas anteriormente, con todas las celdas vacías.),
    y tableroOponente(igual que tableroLocal, pero del oponente.)
    """
    # almacena las dimensiones del tablero.
    dimensiones: tuple[int, int] = (cantidadDeFilas, cantidadDeColumnas)

    tableroJugador1: Tablero = nuevoTablero(cantidadDeFilas, cantidadDeColumnas)
    tableroJugador2: Tablero = nuevoTablero(cantidadDeFilas, cantidadDeColumnas)

    res: EstadoJuego = (dimensiones, barcosDisponibles, [UNO], tableroJugador1, tableroJugador2)
    return res

def nuevoTablero(cantidadDeFilas: int, cantidadDeColumnas: int) -> Tablero:
    """
    Devuelve un tablero vacío formado por dos grillas independientes, cada una de tamaño
    cantidadDeFilas x cantidadDeColumnas y con todas sus celdas en VACÍO.
    """

    grillaLocal: Grilla = []
    grillaOponente: Grilla = []

    for _ in range(cantidadDeFilas):

        filaLocal: list[Celda] = []
        filaOponente: list[Celda] = []

        for _ in range(cantidadDeColumnas):
            filaLocal.append(VACÍO)
            filaOponente.append(VACÍO)

        grillaLocal.append(filaLocal)
        grillaOponente.append(filaOponente)
    
    return (grillaLocal, grillaOponente)

# Ejercicio 3

def esEstadoDeJuegoVálido(estadoDeJuego: EstadoJuego) -> bool:
    """
    Indica si el estado de juego es válido;

    PRE: True

    Args: estadoDeJuego (EstadoJuego): todos los parametros presentes en el estadoDeJuego (dimensiones, barcos disponibles, turno actual, tablero local, tablero del oponente)

    Returns: True si cumple con todas las condicioes, False si no.
    """
    # valida el límite de filas (alto). debe estar entre 1 y 26, inclusive.
    if cantidadDeFilasEstadoJuego(estadoDeJuego) < 1 or cantidadDeFilasEstadoJuego(estadoDeJuego) > 26:
        return False

    # valida el limite de columnas (ancho). debe ser al menos 1.
    if cantidadDeColumnasEstadoJuego(estadoDeJuego) < 1:
        return False

    # valida que solo haya un jugador con el turno actual.
    # el estado del turno (indice 2) debe ser una lista de un unico elemento.
    if len(estadoDeJuego[2]) != 1:
        return False
    
    # valida que haya al menos un barco disponible.
    if len(barcosDisponibles(estadoDeJuego)) < 1:
        return False

    # valida que ambos tableros (el local y el del oponente) sean validos, con base en estadoDeJuego (verifica dimensiones y barcos).
    # requiere que AMBOS tableros sean válidos.
    if not(tableroValidoEnJuego(tableroDeJugador(estadoDeJuego, UNO), estadoDeJuego)) or not(tableroValidoEnJuego(tableroDeJugador(estadoDeJuego, DOS), estadoDeJuego)):
        return False

    # valida la consistencia de las posiciones atacadas: las posiciones marcadas como VACIO/AGUA/BARCO en el tablero de un jugador deben corresponder a las celdas atacadas en el tablero del oponente.
    if not(coincidenPosicionesAtacadas(tableroDeJugador(estadoDeJuego, UNO), tableroDeJugador(estadoDeJuego, DOS))):
        return False

    return True

def tableroValidoEnJuego(tablero: Tablero, estadoDeJuego: EstadoJuego) -> bool:
    """
    verifica si el tablero es válido.
    
    PRE: True

    Args: tablero (Tablero): son las dos grillas, una es la grillaLocal y otra la grillaOponente;
          estadoDeJuego (EstadoJuego): todos los parametros presentes en el estadoDeJuego (dimensiones, barcos disponibles, turno actual, tablero local, tablero del oponente)    

    Returns: devuelve True si las dos grillas son válidas y si los barcos en la grilla coinciden con los barcos disponibles, y False si no.
    """
    return grillaVálidaEnJuego(grillaLocal(tablero), estadoDeJuego) and grillaVálidaEnJuego(grillaOponente(tablero), estadoDeJuego) and coincidenBarcosEnGrilla(barcosDisponibles(estadoDeJuego), grillaLocal(tablero)) 

def coincidenBarcosEnGrilla(barcos: list[Barco], grilla: Grilla) -> bool:
    """
    Compara si los tamaños de los "barcos" disponibles son exactamente los mismos que los tamaños de los barcos que se encuentran posicionados en "grilla"

    PRE: esGrillaVálida(grilla)

    Args: barcos (list[Barco]): recibe los barcosDisponibles(estadoDeJuego);
        grilla (Grilla): recibe la grillaLocal del tablero pasado.

    Returns: True si coinciden los barcos con la grilla. 
    """
    return mismosElementos(barcos, tamaños(barcosEnGrilla(grilla)))

def tamaños(barcos: list[BarcoEnGrilla]) -> list[int]:
    """
    Genera una lista con el tamaño de cada BarcoEnGrilla.

    PRE: sonBarcosVálidos(barcos)

    Args: barcos (list[BarcoEnGrilla]): es una lista de barcos, donde cada barco es una lista de posiciones.

    Returns: Una lista con los tamaños de cada barco. 
    """
    res:list[int] = []
    for barco in barcos:
        tamaño = tamañoBarco(barco)
        res.append(tamaño)
    return res

def mismosElementos(lista1: list[Barco], lista2: list[Barco]) -> bool:
    """
    Comprueba si las dos listas contienen exactamente los mismos elementos y la misma cantidad de apariciones (sin importar el orden).

    PRE: True

    Args: lista1, lista2 (list[Barco]): recibe dos listas de barcos.

    Returns: True si las dos listas son iguales en elementos y en cantidad de apariciones, y False si no.
    """
    res: bool = True

    if len(lista1) != len(lista2):
        res = False
    
    for elemento in lista1:
        if cantidadDeApariciones(elemento,lista1) != cantidadDeApariciones(elemento, lista2):
            res = False

    return res

def coincidenPosicionesAtacadas(tablero: Tablero, tableroOponente: Tablero) -> bool:
    """
    Verifica que no haya ninguna inconsistencia en las posiciones que fueron atacadas y en la cantidad de disparos de los jugadores.

    PRE: True

    Args: tablero (Tablero): son las dos grillas, una es la grillaLocal y otra la grillaOponente; (pero este tablero es local)
          tableroOponente (Tablero): son las dos grillas, una es la grillaLocal y otra la grillaOponente (pero este tablero es del oponente)

    Returns: True si no detecta ninguna inconsistencia en las celdas que atacaron con las celdas que recibieron el ataque, y que ninguno de los jugadores haya disparado más que el otro (que la diferencia esté entre 0 y 1), y False si no.
    """
    res: bool = True
    posicion: Posición = ["A", 1]

    # son los contadores de ataques de cada jugador.
    n1 = 0
    n2 = 0

    # i itera totalCeldas veces.
    totalCeldas: int = cantidadDeColumnasGrilla(tablero[0])*cantidadDeFilasGrilla(tablero[0])
    i = 0
    while i < totalCeldas:
        # tablero[1] es la grila de disparos de UNO y tableroOponente[0] es la grilla de barcos de DOS.
        celdaAtaqueUno: Celda = celdaEnPosición(tablero[1], posicion)
        celdaAtacadaDos: Celda = celdaEnPosición(tableroOponente[0], posicion)

        if celdaAtaqueUno != VACÍO:
            # cuenta un disparo de jugador1.
            n1 += 1

            # si se encuentra alguna inconsistencia en la celda que fue atacada (por jugador1) con la celda que recibió el ataque (de jugador2), entonces el estado de juego es invalido.
            if (celdaAtaqueUno == AGUA and celdaAtacadaDos == BARCO) or (celdaAtaqueUno == BARCO and celdaAtacadaDos == VACÍO):
                res = False
        
        # tableroOponente[1] es la grilla de disparos de DOS y tablero[0] es la grilla de barcos de UNO.
        celdaAtaqueDos: Celda = celdaEnPosición(tableroOponente[1], posicion)
        celdaAtacadaUno: Celda = celdaEnPosición(tablero[0], posicion)

        if celdaAtaqueDos != VACÍO:
            # cuenta un disparo de jugador2.
            n2 +=1

            # si se encuentra alguna inconsistencia en la celda que fue atacada (por jugador 2) con la celda que recibió el ataque (de jugador1), entonces el estado de juego es invalido.
            if (celdaAtaqueDos == AGUA and celdaAtacadaUno == BARCO) or (celdaAtaqueDos == BARCO and celdaAtacadaUno == VACÍO):
                res = False
        # vamos a posicionSiguiente SI no es la última posición de la grilla.
        if not(esLaÚltimaPosiciónEnGrilla(posicion, tablero[0])):
            posicion = posiciónSiguienteEnGrilla(posicion, tablero[0])
        
        i += 1

    # valido que la diferencia de disparos de los dos jugadores esté entre 0 y 1.  
    if not(0 <= n1-n2 and n1-n2 <= 1):
        res = False
    
    return res

# Ejercicio 4

def dispararEnPosición(estado_juego: EstadoJuego, posición: Posición) -> ResultadoDisparo:
    """
    Simula un disparo en una posición, actualiza el estado del juego y devuelve el resultado.

    PRE: JuegoVálido (esEstadoDeJuegoVálido(estadoDeJuego))
    PRE: laPosiciónEsVálidaEnLaGrilla (esPosiciónVálidaEnGrilla(posición, grillaOponente(tableroDeJugador(estadoDeJuego, turno(estadoDeJuego)))))
    PRE: posiciónNoAtacada (celdaEnPosición(grillaOponente(tableroDeJugador(estadoDeJuego, turno(estadoDeJuego))), posición) = VACÍO

    Args:
        estadoDeJuego (EstadoJuego): El estado de juego del juego.
        posición (Posición): La posición de ataque.

    MOD: 
        estado_juego: actualiza las grillas para anotar el disparo y cambia el turno

    Returns:
        NADA si la posición atacada es VACÍO y TOCADO si es barco         
    """
    res: ResultadoDisparo = NADA
    jugador_actual: Jugador = turno(estado_juego)
 
    #si el jugador actual es UNO, entonces el oponente es DOS y viceversa
    if jugador_actual == UNO: 
        oponente: Jugador = DOS
    else:
        oponente: Jugador = UNO
  
    #defino los tableros del jugador actual y del oponente
    tablero_local: Tablero = tableroDeJugador(estado_juego, jugador_actual)  
    tablero_oponente: Tablero = tableroDeJugador(estado_juego, oponente)
 
    #grilla local del oponente (donde el oponente tiene posicionado sus barcos)
    grilla_local_del_oponente: Grilla = grillaLocal(tablero_oponente) 
 
    #grilla oponente del local (donde hace el seguimiento de sus erorres y aciertos)
    grilla_oponente_del_local: Grilla = grillaOponente(tablero_local) 
 
    #se fija si en la posicion de la grilla local del oponente hay un barco
    if celdaEnPosición(grilla_local_del_oponente, posición) == BARCO:  
        #si hay un barco, cambia el res a TOCADO
        res = TOCADO 
     
        #actualiza la grilla de seguimiento del opononte del local, cambia la celda por barco
        cambiarCeldaGrilla(grilla_oponente_del_local, posición, BARCO) 
     
    else:
        #cambia la celda del disparo fallido (VACIO) por AGUA
        cambiarCeldaGrilla(grilla_oponente_del_local, posición, AGUA)    
     
        #cambia la celda de la grilla local del oponente (VACIO) por AGUA
        cambiarCeldaGrilla(grilla_local_del_oponente, posición, AGUA)

    #cambia el turno del estado de juego
    cambiarTurno(estado_juego) 
    return res

# Ejercicio 5
#cambiamos en la biblioteca la funcion hayPosicionAdyacenteAl y posicionAdyacenteAl. 
def barcosEnGrilla(grilla: Grilla) -> list[BarcoEnGrilla]:
    """
    Escanea la grilla *grilla* y devuelve una lista con las posiciones que ocupan los barcos.

    PRE: 
        La grilla *grilla* está correctamente formada, contiene celdas válidas 
        (VACÍO o BARCO) y al menos una posición inicial válida.

    Args:
        grilla (Grilla): Matriz de celdas que representa el campo de juego.

    Returns:
        list[BarcoEnGrilla]: 
            Una lista donde cada elemento representa un barco encontrado en la grilla. 
            Cada barco está formado por una lista de posiciones consecutivas 
            (en horizontal o vertical) que contienen la celda BARCO.
    """
    #Definir BarconEnGrilla como lista vacia:
    listaPosicionesBarco: list[Posición] = []
    listaBarcoEnGrilla: list[BarcoEnGrilla] = []
    #Definir Posición Actual, va a ser la posición que itere la grilla, comienza en A1:
    posicionActual = primeraPosiciónEnGrilla(grilla)

    while esPosiciónVálidaEnGrilla(posicionActual, grilla): # Si la posicion es valida, chequea barcos adyacentes derecha y abajo
            if celdaEnPosición(grilla,posicionActual) == BARCO and not posicionYaEnLista(posicionActual, listaBarcoEnGrilla):
                posicionBarco = posicionActual #Que sea una posicion auxliar la que recorre en los while
                listaPosicionesBarco.append(posicionBarco) #Agregar posición a lista

                while hayBarcoAl(grilla,posicionBarco,DERECHA) and esPosiciónVálidaEnGrilla((posicionBarco[0], posicionBarco[1] + 1), grilla): #si hay barco a la derecha, agregar posicion a la lista.
                    posicionBarco = ((posicionBarco[0], posicionBarco[1] + 1))
                    listaPosicionesBarco.append(posicionBarco)

                while hayBarcoAl(grilla,posicionBarco,ABAJO) and esPosiciónVálidaEnGrilla((chr(ord(posicionBarco[0]) + 1), posicionBarco[1]), grilla): #si hay barco abajo, agregar posicion a la lista.
                    posicionBarco = (chr(ord(posicionBarco[0]) + 1), posicionBarco[1])
                    listaPosicionesBarco.append(posicionBarco)

                listaBarcoEnGrilla.append(listaPosicionesBarco) #Agrega la lista de posiciones del barco recien iterado a la lista de barcos en grilla
                listaPosicionesBarco = [] #Reseteamos la lista de posiciones para el siguiente barco
            

            posicionActual = posiciónSiguienteEnGrilla(posicionActual, grilla)
            
            
    return listaBarcoEnGrilla
    

def posicionYaEnLista(posicion: Posición, listaBarcos: list[BarcoEnGrilla]) -> bool: 
    """
    Indica si la posición *posicion* pertenece como elemento a alguna de las listas *BarcoEnGrilla* dentro de *listaBarcos*.

    PRE: 
        La lista *listaBarcos* puede estar vacía o contener una o más listas de posiciones válidas.

    Args:
        posicion (Posición): La posición a verificar.
        listaBarcos (list[BarcoEnGrilla]): Lista de barcos ya detectados, donde cada barco es una lista de posiciones.

    Returns:
        bool: 
            True si la posición *posicion* ya pertenece a alguno de los barcos en *listaBarcos*.
            False en caso contrario.
    """
    for listaPosiciones in listaBarcos:
        if pertenecePosición(posicion, listaPosiciones):
            return True
    return False

# Ejercicio 6
def elJugadorConMejorPuntería(estadoDeJuego: EstadoJuego) -> Jugador:
    """
    Retorna el nombre del jugador con mejor puntería.

    PRE: 
        JuegoVálido (esEstadoDeJuegoVálido(estadoDeJuego))
        losJugadoresNoTienenLaMismaPunteria: (punteriaDeJugador(estadoDeJuego, UNO) ̸= punteriaDeJugador(estadoDeJuego, DOS))

    Args:
        estadoDeJuego (EstadoDeJuego): El estado de juego al momento de evaluar la punteria de cada jugador.
 
    Returns:
        UNO si es el jugador con mejor punteria, DOS si no lo es.
    """
 # Calcula la punteria de ambos jugadores
    punteria_uno: int = punteriaDeJugador(estadoDeJuego, UNO)
    punteria_dos: int = punteriaDeJugador(estadoDeJuego, DOS)
    
    # Devuelve el que tenga mayor puntaje
    if punteria_uno > punteria_dos:
        return UNO
    else:
        return DOS 


def punteriaDeJugador(estadoDeJuego: EstadoJuego, jugador: Jugador) -> int:
    """
    Calcula un puntaje de puntería para el jugador dado.

    La puntería se modela como un puntaje entero que combina:
      - La cantidad de barcos del oponente que el jugador descubrió
        (es decir, barcos con al menos una de sus posiciones alcanzada).
      - Un castigo por la cantidad de disparos fallidos (celdas marcadas como AGUA).

    PRE:
        JuegoVálido (esEstadoDeJuegoVálido(estadoDeJuego))

    Args:
        estadoDeJuego (EstadoDeJuego): El estado actual del juego.
        jugador (Jugador): El jugador del cual se quiere calcular la puntería.

    Returns:
        int: la puntería calculada.
    """
    #Calcula barcos descubiertos
    cantidad_barcos_descubiertos = cantidadDeBarcosDescubiertos(estadoDeJuego, jugador)
    
    #Calcula cantidad de aguas del jugador 
    tablero_jugador = tableroDeJugador(estadoDeJuego, jugador)
    grilla_oponente_del_jugador = grillaOponente(tablero_jugador)
    cantidad_de_aguas = cantidadDePosicionesConAgua(grilla_oponente_del_jugador)
    
    #resta la cantidad de aguas a la cantidad de disparos para obtener la punteria del jugador
    return cantidad_barcos_descubiertos - cantidad_de_aguas


def cantidadDeBarcosDescubiertos(estadoDeJuego: EstadoJuego, jugador: Jugador) -> int:
    """
    Cuenta cuántos barcos del oponente fueron descubiertos por el jugador.

    Decimos que un barco del oponente está *descubierto* cuando
    al menos una de las posiciones que ocupa fue alcanzada por un disparo del
    jugador.

    PRE:
        JuegoVálido (esEstadoDeJuegoVálido(estadoDeJuego))

    Args:
        estadoDeJuego (EstadoDeJuego): El estado actual del juego.
        jugador (Jugador): El jugador que realizó los disparos.

    Returns:
        int: La cantidad de barcos del oponente que tienen al menos un impacto.
    """
    cantidadBarcosDescubiertos: int = 0
    
    #Identifica al oponente
    if jugador == UNO:
        oponente: Jugador = DOS
    else:
        oponente = UNO
    
    #Obtiene la grilla local del oponente, donde tiene sus barcos posicionados
    tablero_del_oponente: Tablero = tableroDeJugador(estadoDeJuego, oponente)
    grilla_local_del_oponente: Grilla = grillaLocal(tablero_del_oponente)
    
    #Obtiene la lista de barcos del oponente 
    barcos_del_oponente: list[BarcoEnGrilla] = barcosEnGrilla(grilla_local_del_oponente)
    
    #Obtiene la grilla visitante del local, donde el local marca sus disparos
    tablero_del_local: Tablero = tableroDeJugador(estadoDeJuego, jugador)
    grilla_visitante_del_local: Grilla = grillaOponente(tablero_del_local)
    
    #Cuenta cuántos barcos fueron descubiertos
    for barco in barcos_del_oponente:
        if barcoDescubiertoEn(barco, grilla_visitante_del_local):
            cantidadBarcosDescubiertos = cantidadBarcosDescubiertos + 1
            
    return cantidadBarcosDescubiertos
 

def cantidadDePosicionesConAgua(grilla: Grilla) -> int:
    """
    Cuenta la cantidad de celdas que contienen AGUA (es decir disparos fallidos) en una grilla.

    PRE:
        laGrillaEsVálida (esGrillaVálida(grilla))

    Args:
        grilla (Grilla): La grilla a evaluar.

    Returns:
        int: La cantidad de posiciones marcadas como AGUA.
    """
    CantidadDeAguas: int = 0
    posicionActual: Posición = primeraPosiciónEnGrilla(grilla)
 
    #Itera cada celda empezando por la primera posicion
    totalCeldas: int = cantidadDeColumnasGrilla(grilla)*cantidadDeFilasGrilla(grilla)
    i: int = 0
    while i < totalCeldas:
     
        #si la celda es AGUA, la suma al resultado
        if celdaEnPosición(grilla, posicionActual) == AGUA:
             CantidadDeAguas = CantidadDeAguas + 1
    
        #si no es AGUA, continua con la siguiente posicion
        if not esLaÚltimaPosiciónEnGrilla(posicionActual, grilla):
             posicionActual = posiciónSiguienteEnGrilla(posicionActual ,grilla)     
    
        i = i + 1
         
    return CantidadDeAguas


def barcoDescubiertoEn(barco: BarcoEnGrilla, grilla: Grilla) -> bool:
    """
    Indica si un barco ya fue descubierto en una grilla de disparos.

    Un barco se considera descubierto en una grilla de disparos cuando al menos
    una de las posiciones que ocupa aparece como impactada en dicha grilla.

    PRE:
        laGrillaEsVálida (esGrillaVálida(grilla))
        elBarcoEsVálido (esBarcoVálido(barco))
        elBarcoEsVálidoEnLaGrilla (sonPosicionesVálidasEnGrilla(barco, grilla))

    Args:
        barco (BarcoEnGrilla): La lista de posiciones de un barco.
        grilla (Grilla): La grilla donde se verifican los disparos.

    Returns:
        bool: True si al menos una posición del barco no es VACÍO en la grilla, False si no.
    """
    res: bool = False
    
    # Recorre las posiciones del barco
    for posicion in barco:
        celda: Celda = celdaEnPosición(grilla, posicion)
        # Si la celda no es VACÍO, ya cuenta como descubierto.
        if celda != VACÍO:
            res = True
            
    return res