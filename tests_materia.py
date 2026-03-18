import unittest
from batallaNaval import *

# Tests
# Tests Ejercicio 1
class cantidadDeBarcosDeTamaño_Test(unittest.TestCase):
    def test_longitud_2_hay_uno_en_el_medio(self): # Un ejemplo de test
        barcos = [[('H',3), ('H',4), ('H',5)],
                  [('F',4), ('E',4)],
                  [('B',4), ('B',3), ('B',2)]]       
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,2),1)
        self.assertEqual(barcos, [[('H',3), ('H',4), ('H',5)],
                                  [('F',4), ('E',4)],
                                  [('B',4), ('B',3), ('B',2)]] )
    
    def test_son_todos_tamaño_n(self): 
        barcos = [[('H',3), ('H',4)],
                  [('F',4), ('E',4)],
                  [('B',4), ('B',3)]]       
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,2),3)
        
    def test_no_hay_ninguno_de_tamaño_n(self): 
        barcos = [[('H',3), ('H',4), ('H',5)],
                  [('F',4), ('E',4)],
                  [('B',4), ('B',3), ('B',2)]]       
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,1),0)

    def test_hay_uno_ultimo(self): 
        barcos = [[('H',3), ('H',4), ('H',5)],
                  [('F',4), ('E',4), ('D',4)],
                  [('B',4), ('B',3)]]       
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos,2),1)

    def test_lista_barcos_vacia(self):  
        barcos = []
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos, 2), 0)

    def test_mas_largo(self):
        barcos = [[('A', 1)],
                  [('F',4), ('E',4), ('D',4)], 
                  [('J', 7), ('J', 8), ('J', 9), ('J', 10)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos, 4), 1)

    def test_tamaño_cero_o_negativo(self):
        barcos = [[('A', 1)], [('H', 3), ('H', 4)]]
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos, 0), 0)
        self.assertEqual(cantidadDeBarcosDeTamaño(barcos, -5), 0)
        
# Tests Ejercicio 2
class nuevoJuego_Test(unittest.TestCase):

    def test_grilla_local_y_oponente_son_independientes(self):

        juego = nuevoJuego(2, 2, [1])

        # Tablero de UNO
        tablero_uno = juego[3]
        grilla_local = tablero_uno[0]
        grilla_oponente = tablero_uno[1]

        # Modifico la grilla local en A1
        grilla_local[0][0] = BARCO

        # La grilla oponente NO debería haber cambiado
        self.assertEqual(grilla_oponente[0][0], VACÍO)
    
    def test_modificar_grilla_uno_no_afecta_dos(self):

        juego = nuevoJuego(2, 2, [1])
        tablero_uno = juego[3]
        tablero_dos = juego[4]

        grilla_local_jugador_uno = tablero_uno[0]
        grilla_local_jugador_dos = tablero_dos[0]

        grilla_local_jugador_uno[0][0] = BARCO

        self.assertEqual(grilla_local_jugador_dos[0][0], VACÍO)
        
    def test_2x2_y_un_barco_longitud_2(self): 
        grilla= [[VACÍO, VACÍO], [VACÍO, VACÍO]]
        
        juego = nuevoJuego(2,2,[2])
        self.assertEqual(juego, ((2,2), [2], [UNO], (grilla, grilla), (grilla, grilla)))

    def test_1x1_y_un_barco(self): 
        grilla = [[VACÍO]]
        
        juego = nuevoJuego(1,1,[1])
        self.assertEqual(juego, ((1,1), [1], [UNO], (grilla,grilla), (grilla,grilla)))

    def test_3x2(self): 
        grilla = [[VACÍO, VACÍO],[VACÍO, VACÍO],[VACÍO, VACÍO]]
    
        juego = nuevoJuego(3,2,[1])
        self.assertEqual(juego, ((3,2), [1], [UNO], (grilla, grilla), (grilla, grilla)))
    
    def test_2x3(self):
        grilla = [[VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]]
        
        juego = nuevoJuego(2,3,[1])
        self.assertEqual(juego, ((2,3), [1], [UNO], (grilla, grilla), (grilla, grilla)))
    
    def test_lista_barcos_vacia(self):
        grilla = [[VACÍO]]
        
        juego = nuevoJuego(1, 1, [])
        self.assertEqual(juego, ((1,1), [], [UNO], (grilla, grilla), (grilla, grilla)))

    def test_multiples_barcos_disponibles(self):
        barcos = [5, 4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
        
        grilla = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]
        
        juego = nuevoJuego(10, 10, [5,4,3,3,2,2,2,1,1,1,1])
        self.assertEqual(juego, ((10,10), barcos, [UNO], (grilla, grilla), (grilla, grilla)))

# Tests Ejercicio 3
class esEstadoDeJuegoVálido_Test(unittest.TestCase):
    def test_grilla_DOS_local_no_coincide_con_disponibles(self): 
        # la grillaDOSlocal tiene un solo barco de tamaño 3, en lugar de dos de tamaño 2.
        grillaUnoLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, BARCO, VACÍO],
                          [VACÍO, VACÍO, BARCO, VACÍO]]
        
        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, BARCO, BARCO, BARCO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        estado = ((4,4), [2,2], [DOS], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
        esEstadoDeJuegoVálido(estado)
        self.assertFalse(esEstadoDeJuegoVálido(estado))        
        self.assertEqual(estado, ((4,4), [2,2], [DOS], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente)))

    def test_dimensiones_correctas_pero_grillas_mas_chicas(self):
        
        dimensiones = (3, 3)
        barcos = [1] 
        turno = [UNO]

        # (filas < filas declaradas)
        grilla_barcos_2x3: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, BARCO, VACÍO],
        ]
        grilla_disparos_2x3: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
        ]

        tablero1: Tablero = (grilla_barcos_2x3, grilla_disparos_2x3)
        tablero2: Tablero = (grilla_barcos_2x3, grilla_disparos_2x3)

        estado: EstadoJuego = (dimensiones, barcos, turno, tablero1, tablero2)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_dimensiones_incorrectas_pero_grillas_correctas(self):
        # No coinciden las grillas y las dimensiones
        dimensiones = (10, 10)
        barcos = [1]  
        turno = [UNO]

       
        grilla_barcos_2x2: Grilla = [
            [BARCO, VACÍO],
            [VACÍO, VACÍO],
        ]
        grilla_disparos_2x2: Grilla = [
            [VACÍO, VACÍO],
            [VACÍO, VACÍO],
        ]

        tablero1: Tablero = (grilla_barcos_2x2, grilla_disparos_2x2)
        tablero2: Tablero = (grilla_barcos_2x2, grilla_disparos_2x2)

        estado: EstadoJuego = (dimensiones, barcos, turno, tablero1, tablero2)

        # El estado es incoherente: dimensiones != tamaño real de las grillas
        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_grilla_local_y_oponente_vacias(self):
        dimensiones = (3, 3)
        barcos: list[int] = []       
        turno: list[Jugador] = [UNO]

        grilla_vacia: Grilla = [] 

        tablero1: Tablero = (grilla_vacia, grilla_vacia)
        tablero2: Tablero = (grilla_vacia, grilla_vacia)

        estado: EstadoJuego = (dimensiones, barcos, turno, tablero1, tablero2)

        # Un estado con grillas vacías es invalido
        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_tableros_con_distintas_dimensiones(self):
        dimensiones = (3, 3)
        barcos = [1]
        turno = [UNO]

        # tablero UNO: 3x3
        grilla_barcos_uno: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, BARCO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
        ]
        grilla_disparos_uno: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
        ]
        tablero1: Tablero = (grilla_barcos_uno, grilla_disparos_uno)

        # tablero DOS: 2x3 (una fila menos)
        grilla_barcos_dos: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
        ]
        grilla_disparos_dos: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
        ]
        tablero2: Tablero = (grilla_barcos_dos, grilla_disparos_dos)

        estado: EstadoJuego = (dimensiones, barcos, turno, tablero1, tablero2)

        # El estado debería ser inválido porque los dos tableros no tienen las mismas dimensiones
        self.assertFalse(esEstadoDeJuegoVálido(estado))
    
    def test_filas_max(self):

        tableroLocal = ([[BARCO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [BARCO]], [[VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO]])

        tableroOponente = ([[BARCO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [BARCO]], [[VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO]])

        estado = ((26,1), [1,1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((26,1), [1,1], [UNO], tableroLocal, tableroOponente))

    def test_minimo(self):
        tableroLocal = ([[BARCO]], [[VACÍO]])
        tableroOponente = ([[BARCO]], [[VACÍO]])

        estado = ((1,1), [1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)
        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((1,1), [1], [UNO], tableroLocal, tableroOponente))

    def test_0_columnas(self):
        tablero = ([[]], [[]])

        estado = ((26,0), [], [UNO], tablero, tablero)
        esEstadoDeJuegoVálido(estado)
        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_filas_mayor_26(self): 
        grillaUnoLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, BARCO, VACÍO],
                          [VACÍO, VACÍO, BARCO, VACÍO]]
        
        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosLocal = [[VACÍO, VACÍO, VACÍO, VACÍO], 
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, BARCO, BARCO, BARCO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        estado = ((27,4), [2,2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
        esEstadoDeJuegoVálido(estado)
        self.assertFalse(esEstadoDeJuegoVálido(estado))        
        self.assertEqual(estado, ((27,4), [2,2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente)))

    def test_sin_barcos_disponibles(self):  # no hay barcos disponibles
        grillaUnoLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        grillaDosLocal = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]

        estado = ((4,4), [], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
        esEstadoDeJuegoVálido(estado)
        self.assertFalse(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((4,4), [], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente)))

    def test_tablero_dos_barco_invalido(self):  # la grillaDOSlocal tiene un barco de tamaño 3 en lugar de 2+2
        grillaUnoLocal = [[BARCO, BARCO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, BARCO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaUnoOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosLocal = [[VACÍO, BARCO, BARCO, BARCO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        grillaDosOponente = [[VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        estado = ((4,4), [2,2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente))
        esEstadoDeJuegoVálido(estado)
        self.assertFalse(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((4,4), [2,2], [UNO], (grillaUnoLocal, grillaUnoOponente), (grillaDosLocal, grillaDosOponente)))

    def test_todo_es_barco_horizontal(self):
             
        tableroLocal = ([[BARCO, BARCO, BARCO, BARCO, BARCO]], [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        tableroOponente = ([[BARCO, BARCO, BARCO, BARCO, BARCO]], [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])

        estado = ((1,5), [5], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((1,5), [5], [UNO], tableroLocal, tableroOponente))

    def test_todo_es_barco_vertical(self):
             
        tableroLocal = ([[BARCO], [BARCO], [BARCO], [BARCO], [BARCO]], [[VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO]])
        tableroOponente = ([[BARCO], [BARCO], [BARCO], [BARCO], [BARCO]], [[VACÍO], [VACÍO], [VACÍO], [VACÍO], [VACÍO]])

        estado = ((5,1), [5], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((5,1), [5], [UNO], tableroLocal, tableroOponente))

    def test_barco_inicio_final(self):

        tableroLocal = ([[BARCO, BARCO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO]], [[AGUA, AGUA, VACÍO, VACÍO], [AGUA, AGUA, AGUA, AGUA], [AGUA, AGUA, AGUA, AGUA], [VACÍO, AGUA, AGUA, AGUA]])

        tableroOponente = ([[VACÍO, VACÍO, BARCO, BARCO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO]], [[VACÍO, VACÍO, AGUA, AGUA], [AGUA, AGUA, AGUA, AGUA], [AGUA, AGUA, AGUA, AGUA], [AGUA, AGUA, AGUA, VACÍO]])

        estado = ((4,4), [2,1], [DOS], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((4,4), [2,1], [DOS], tableroLocal, tableroOponente))

    def test_hay_misma_cantidad_barcos(self):

        tableroLocal = ([[VACÍO, BARCO, VACÍO], [VACÍO, BARCO, VACÍO], [VACÍO, BARCO, VACÍO]], [[VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]])
        tableroOponente = ([[BARCO, BARCO, BARCO], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]], [[VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]])

        estado = ((3,3), [3], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertTrue(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((3,3), [3], [UNO], tableroLocal, tableroOponente))

    def test_barcos_no_coinciden(self):

        tableroLocal = ([[BARCO, BARCO, BARCO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO], [VACÍO, VACÍO, VACÍO, BARCO], [VACÍO, BARCO, VACÍO, BARCO]], [[AGUA, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, AGUA]])

        tableroOponente = ([[VACÍO, BARCO, BARCO, BARCO], [BARCO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO]], [[VACÍO, VACÍO, VACÍO, AGUA], [AGUA, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO]])

        estado = ((4,4), [3,2,1], [DOS], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_jugadorUno_ataco_mas(self):
        
        tableroLocal = ([[BARCO, BARCO, BARCO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO], [VACÍO, VACÍO, VACÍO, BARCO], [VACÍO, BARCO, VACÍO, VACÍO]], [[AGUA, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [AGUA, AGUA, AGUA, AGUA]])
        tableroOponente = ([[VACÍO, BARCO, BARCO, BARCO], [BARCO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO]], [[VACÍO, VACÍO, VACÍO, AGUA], [AGUA, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO]])

        estado = ((4,4), [3,2,1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_dos_turnos_a_la_vez(self):
        grilla_vacia = [[VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO],
                             [VACÍO, VACÍO, VACÍO, VACÍO]]
        
        estado = ((4,4), [2,2],[UNO, DOS],(grilla_vacia, grilla_vacia),(grilla_vacia, grilla_vacia))
        
        self.assertFalse(esEstadoDeJuegoVálido(estado))
        self.assertEqual(estado, ((4,4), [2,2],[UNO, DOS],(grilla_vacia, grilla_vacia),(grilla_vacia, grilla_vacia)))

    def test_marca_agua_pero_tiene_barco(self):
        tableroLocal = ([[BARCO, VACÍO], [VACÍO, VACÍO]], [[VACÍO, VACÍO], [VACÍO, AGUA]])
        tableroOponente = ([[VACÍO, VACÍO], [VACÍO, BARCO]], [[AGUA, VACÍO], [VACÍO, VACÍO]])

        estado = ((2,2), [1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_marca_barco_pero_tene_agua(self):
        tableroLocal = ([[VACÍO, BARCO], [VACÍO, VACÍO]], [[VACÍO, VACÍO], [VACÍO, BARCO]])
        tableroOponente = ([[VACÍO, VACÍO], [BARCO, VACÍO]], [[BARCO, VACÍO], [VACÍO, VACÍO]])

        estado = ((2,2), [1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_grilla_distinta_dimensiones(self):
        tableroLocal = ([[VACÍO, VACÍO], [VACÍO, BARCO]], [[VACÍO, VACÍO], [VACÍO, VACÍO]])
        tableroOponente = ([[VACÍO, BARCO], [VACÍO, VACÍO]], [[VACÍO, VACÍO]])

        estado = ((2,2), [1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

    def test_dimension_distinta_grilla(self):
        tableroLocal = ([[VACÍO, VACÍO], [VACÍO, BARCO]], [[VACÍO, VACÍO], [VACÍO, VACÍO]])
        tableroOponente = ([[VACÍO, BARCO], [VACÍO, VACÍO]], [[VACÍO, VACÍO]])

        estado = ((3,3), [1], [UNO], tableroLocal, tableroOponente)
        esEstadoDeJuegoVálido(estado)

        self.assertFalse(esEstadoDeJuegoVálido(estado))

# Tests Ejercicio 4
class DispararEnPosición_Test(unittest.TestCase):
    def test_disparo_en_posicion_vacia(self):
        estado = ((5,5), [3, 2], [UNO],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )
        
        estado_esperado = ((5,5), [3, 2], [DOS],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[AGUA, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[AGUA, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )
        resultado = dispararEnPosición(estado, ("A", 1))
        self.assertEqual(resultado, NADA)
        self.assertEqual(estado, estado_esperado)

    def test_disparo_en_posicion_barco(self):
        estado = ((5,5), [3, 2], [UNO],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )

        estado_esperado = ((5,5), [3, 2], [DOS],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )    
        resultado = dispararEnPosición(estado, ("B", 1))
        self.assertEqual(resultado, TOCADO)
        self.assertEqual(estado, estado_esperado)    
        
    def test_disparo_en_posicion_barco_turno_dos(self):
        estado = ((2,2), [2], [DOS], ([[VACÍO, BARCO],
                                       [VACÍO, BARCO]], 
                                      [[VACÍO, VACÍO],
                                       [VACÍO, VACÍO]]), 
                                     ([[BARCO, VACÍO],
                                       [BARCO, VACÍO]], 
                                      [[VACÍO, VACÍO],
                                       [VACÍO, VACÍO]])
        )

        estado_esperado = ((2,2), [2], [UNO],
                                     ([[VACÍO, BARCO],
                                       [VACÍO, BARCO]], 
                                      [[VACÍO, VACÍO],
                                       [VACÍO, VACÍO]]), 
                                     ([[BARCO, VACÍO],
                                       [BARCO, VACÍO]], 
                                      [[VACÍO, BARCO],
                                       [VACÍO, VACÍO]])
        )    
        resultado = dispararEnPosición(estado, ("A", 2))
        self.assertEqual(resultado, TOCADO)
        self.assertEqual(estado, estado_esperado) 
           
        
# Tests Ejercicio 5
class barcosEnGrilla_Test(unittest.TestCase):

    def test_barcos_en_ambas_esquinas(self) -> None:
        grilla: Grilla = [
            [BARCO, VACÍO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, VACÍO, BARCO],
        ]

        barcosEsperados: list[BarcoEnGrilla] = [
            [("A", 1)],
            [("C", 3)],
        ]

        self.assertCountEqual(barcosEnGrilla(grilla), barcosEsperados)

    def test_sin_barcos(self):
        grilla: Grilla = [
            [VACÍO, VACÍO],
            [VACÍO, VACÍO],
        ]

        self.assertEqual(barcosEnGrilla(grilla), [])

    def test_barco_tamaño_1(self):
        grilla: Grilla = [
            [VACÍO, VACÍO, VACÍO],
            [VACÍO, BARCO, VACÍO],
            [VACÍO, VACÍO, VACÍO],
        ]

        barcosEsperados: list[BarcoEnGrilla] = [
            [("B", 2)]
        ]

        self.assertEqual(barcosEnGrilla(grilla), barcosEsperados)
    
    def test_barcos_diagonales_no_se_unen(self):
        grilla: Grilla = [
            [BARCO, VACÍO],
            [VACÍO, BARCO],
        ]

        barcosEsperados: list[BarcoEnGrilla] = [
            [("A", 1)],
            [("B", 2)],
        ]

        self.assertCountEqual(barcosEnGrilla(grilla), barcosEsperados)
    
    def test_barco_vertical_hasta_ultima_fila(self):
        grilla: Grilla = [
            [VACÍO, BARCO],
            [VACÍO, BARCO],
            [VACÍO, BARCO],
        ]
        barcosEsperados: list[BarcoEnGrilla] = [
            [("A", 2), ("B", 2), ("C", 2)]
        ]

        self.assertEqual(barcosEnGrilla(grilla), barcosEsperados)



    def test_varios_barcos_distintos_tamanios(self): # Varios barcos de distintos tamaños en una grilla con varios barcos de distintos tamaños
        grilla: Grilla = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
                          [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [BARCO, VACÍO, BARCO, BARCO, VACÍO, BARCO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO, VACÍO]]
        
        barcosEsperados: list[BarcoEnGrilla] = [[('D',3), ('D',4)],
                                                [('B',6), ('B',5), ('B',4)],
                                                [('D',6), ('E',6)],
                                                [('D',1),('C',1), ('B',1)]]
        
        # Pensar! qué pasa si el orden de los barcos en la lista no es el mismo? respeta la especificación?
        self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
        self.assertEqual(grilla, [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [BARCO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
                                  [BARCO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [BARCO, VACÍO, BARCO, BARCO, VACÍO, BARCO, VACÍO],
                                  [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, BARCO, VACÍO]])
        
    def test_un_barco(self): 
        grilla: Grilla = [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                          [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]
        
        barcosEsperados: list[BarcoEnGrilla] = [[('B',6), ('B',5), ('B',4)]]
        
       
        self.assertTrue(barcosEnGrilla(grilla), barcosEsperados)
        self.assertEqual(grilla, [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [VACÍO, VACÍO, VACÍO, BARCO, BARCO, BARCO, VACÍO],
                                  [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
                                  [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])

# Tests Ejercicio 6
class elJugadorConMejorPunteria(unittest.TestCase):

    def test_mejor_punteria_empate_sin_disparos(self):
        estado: EstadoJuego = (
            (2, 2),
            [1],
            [UNO],
            (
                [[VACÍO, VACÍO],
                [VACÍO, VACÍO]],
                [[VACÍO, VACÍO],
                [VACÍO, VACÍO]]
            ),
            (
                [[VACÍO, VACÍO],
                [VACÍO, VACÍO]],
                [[VACÍO, VACÍO],
                [VACÍO, VACÍO]]
            )
        )

        self.assertEqual(punteriaDeJugador(estado, UNO), 0)
        self.assertEqual(punteriaDeJugador(estado, DOS), 0)
        # Comportamiento en empate 
        self.assertEqual(elJugadorConMejorPuntería(estado), DOS)

    def test_uno_solo_agua_dos_sin_disparos(self):
        estado: EstadoJuego = (
            (2, 2),
            [1],
            [UNO],
            (
                [[VACÍO, VACÍO],
                [VACÍO, VACÍO]],
                [[AGUA, VACÍO],
                [VACÍO, VACÍO]]    # disparos UNO: 1 agua
            ),
            (
                [[BARCO, VACÍO],
                [VACÍO, VACÍO]],
                [[VACÍO, VACÍO],
                [VACÍO, VACÍO]]    # disparos DOS: nada
            )
        )

        
        self.assertEqual(elJugadorConMejorPuntería(estado), DOS)

    
    def test_elJugadorConMejorPunteria(self):
        estado = ((4,4), [2, 2], [UNO],
            ([[BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, VACÍO, VACÍO, VACÍO, VACÍO],
             [BARCO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, BARCO, BARCO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]]),
            ([[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [BARCO, BARCO, BARCO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, BARCO, BARCO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]],
            [[VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO],
             [VACÍO, VACÍO, VACÍO, VACÍO, VACÍO]])
        )
        
        resultado_esperado = DOS
        self.assertEqual(elJugadorConMejorPuntería(estado), resultado_esperado)

    def test_todos_disparos_en_agua_del_jugador_1(self):
        estadoDeJuego: EstadoJuego = ((2,2), [1], [UNO], ([[AGUA, AGUA],
                                                           [BARCO, AGUA]], 

                                                          [[AGUA, AGUA],
                                                           [AGUA, VACÍO]]), 

                                     
                                                         ([[AGUA, AGUA],
                                                           [AGUA, BARCO]], 

                                                          [[AGUA, AGUA],
                                                           [BARCO, VACÍO]]))
        
        self.assertEqual(elJugadorConMejorPuntería(estadoDeJuego), DOS)

    def test_todos_disparos_en_agua_del_jugador_2(self):
        estadoDeJuego: EstadoJuego = ((2,2), [1], [UNO], ([[AGUA, AGUA],
                                                           [BARCO, AGUA]], 

                                                          [[VACÍO, AGUA],
                                                           [AGUA, BARCO]]), 

                                     
                                                         ([[AGUA, AGUA],
                                                           [AGUA, BARCO]], 

                                                          [[AGUA, AGUA],
                                                           [VACÍO, AGUA]]))
        
        self.assertEqual(elJugadorConMejorPuntería(estadoDeJuego), UNO)
    
    def test_todos_los_disparos_del_1_son_barcos(self):
        estadoDeJuego: EstadoJuego = ((6,1), [4], [UNO], ([[AGUA, AGUA, BARCO, BARCO, BARCO, BARCO]], 

                                                          [[BARCO, BARCO, BARCO, BARCO, VACÍO, VACÍO ]]), 

                                     
                                                         ([[BARCO, BARCO, BARCO, BARCO, VACÍO, VACÍO]], 

                                                          [[AGUA, AGUA, BARCO, BARCO, VACÍO, VACÍO]]))
        
        self.assertEqual(elJugadorConMejorPuntería(estadoDeJuego), UNO)

    def test_jugador_no_acertó_barcos(self):
        estadoDeJuego = ((2,2), [2], [UNO], ([[VACÍO, VACÍO], [BARCO, BARCO]],
                                        [[VACÍO, VACÍO], [AGUA, AGUA]]),
                                        ([[BARCO, BARCO], [VACÍO, VACÍO]], 
                                         [[VACÍO, VACÍO], [BARCO, BARCO]]))
        
        self.assertEqual(elJugadorConMejorPuntería(estadoDeJuego), DOS)

    def test_gana_por_menos_aguas(self):
        estadoDeJuego = ((3,3), [1], [UNO], 
            ([[BARCO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]], 
             [[BARCO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]]), 
            ([[BARCO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]], 
             [[BARCO, AGUA, AGUA], [VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO]])    
        )
        self.assertEqual(elJugadorConMejorPuntería(estadoDeJuego), UNO)

    def test_punteria_negativa_vs_punteria_mas_negativa(self):
        estadoDeJuego = ((4,4), [1], [UNO],
            ([[BARCO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO]],
             [[AGUA, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO]]), 
            ([[BARCO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO]],
             [[AGUA, AGUA, AGUA, AGUA], [AGUA, AGUA, AGUA, AGUA], [AGUA, AGUA, VACÍO, VACÍO], [VACÍO, VACÍO, VACÍO, VACÍO]]) 
        )
        self.assertEqual(elJugadorConMejorPuntería(estadoDeJuego), UNO)

if __name__ == '__main__':
    unittest.main(verbosity=1)
