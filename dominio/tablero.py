

class Tablero: # Representa el estado del tablero y sus reglas.
    def __init__(self):
        # 9 casillas vacías representadas con espacio
        # Atributo privado — solo accesible desde esta clase
        self.__casilla = [" "] * 9

    def hacer_jugada(self, posicion: int, simbolo: str) -> bool:
        # Valida que la casilla esté libre antes de colocar el símbolo
        # Retorna True si la jugada fue exitosa, False si ya estaba ocupada
        if self.__casilla[posicion] == " ":
            self.__casilla[posicion] = simbolo
            return True
        return False

    def hay_ganador(self, simbolo: str) -> bool: # Recorre las 8 combinaciones ganadoras del tateti
      
        combinaciones = [[0,1,2], [3,4,5], [6,7,8],
                         [0,3,6], [1,4,7], [2,5,8],
                         [0,4,8], [2,4,6]]
        for combinacion in combinaciones:
            if self.__casilla[combinacion[0]] == simbolo and \
               self.__casilla[combinacion[1]] == simbolo and \
               self.__casilla[combinacion[2]] == simbolo:
                return True
        return False

    def esta_lleno(self) -> bool:# Si no hay ningún espacio vacío, el tablero está lleno
        if " " in self.__casilla:
            return False
        return True

    def get_casillas(self) -> list: # Retorna una COPIA de las casillas, no la lista original
    
        return self.__casilla.copy()