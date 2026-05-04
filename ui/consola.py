
def mostrar_tablero(casilla: list) -> None:
    # Dibuja el tablero en consola con formato de grilla
    # Cada fila tiene 3 casillas separadas por |
    # Las filas se separan con una línea de guiones
    print("---------")
    print(f"{casilla[0]} | {casilla[1]} | {casilla[2]}")
    print("---------")
    print(f"{casilla[3]} | {casilla[4]} | {casilla[5]}")
    print("---------")
    print(f"{casilla[6]} | {casilla[7]} | {casilla[8]}")

def mostrar_mensaje(msg: str) -> None:
    # Función genérica para imprimir cualquier mensaje
    # El motor le pasa el texto — la UI solo lo muestra
    print(msg)

def mostrar_ganador(simbolo: str) -> None:
    # Anuncia el ganador con su símbolo ("X" u "O")
    print(f"El Jugador {simbolo} se lleva la victoria!")

def mostrar_empate() -> None:
    # Anuncia el empate cuando el tablero está lleno sin ganador
    print("El juego salió Empate")