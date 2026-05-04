
from dominio.tablero import Tablero
from ui.consola import mostrar_tablero, mostrar_mensaje, mostrar_ganador, mostrar_empate


class Juego:
    def __init__(self, Jugador1, Jugador2):
        # Tablero privado — solo el motor lo controla
        self.__tablero = Tablero()
        # Lista de jugadores — puede ser humano o cualquier bot
        # El motor no sabe ni le importa qué tipo son (polimorfismo)
        self.__jugadores = [Jugador1, Jugador2]
        # Índice del turno actual — 0 para jugador1, 1 para jugador2
        self.__turno = 0

    def jugar(self):
        # Mensaje de bienvenida centralizado en la UI
        mostrar_mensaje("--- Bienvenido al Juego ---")

        # Loop principal — corre hasta que haya ganador o empate
        while True:
            # Obtiene el jugador actual según el índice de turno
            jugador_actual = self.__jugadores[self.__turno]

            # Muestra el estado actual del tablero antes de cada jugada
            mostrar_tablero(self.__tablero.get_casillas())

            # Le pide la jugada al jugador actual
            # Si es humano pide input, si es bot calcula solo (polimorfismo)
            jugada = jugador_actual.hacer_jugada(self.__tablero)

            # Aplica la jugada en el tablero con el símbolo del jugador actual
            self.__tablero.hacer_jugada(jugada, jugador_actual.simbolo)

            # Verifica si el jugador actual ganó con esa jugada
            if self.__tablero.hay_ganador(jugador_actual.simbolo):
                mostrar_tablero(self.__tablero.get_casillas())
                mostrar_ganador(jugador_actual.simbolo)
                break

            # Verifica si el tablero está lleno sin ganador — empate
            if self.__tablero.esta_lleno():
                mostrar_tablero(self.__tablero.get_casillas())
                mostrar_empate()
                break

            # Alterna el turno entre 0 y 1 usando módulo
            # 0 → 1 → 0 → 1 → ...
            self.__turno = (self.__turno + 1) % 2