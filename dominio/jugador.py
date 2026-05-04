from abc import ABC, abstractmethod
from dominio.tablero import Tablero
import random

# CLASE BASE ABSTRACTA — contrato del sistema
# Ningún jugador puede crearse directamente desde
# esta clase. Obliga a las hijas a implementar
# hacer_jugada()  lanza un error.
class Jugador(ABC):
    def __init__(self, simbolo):
        # Atributo privado — nadie lo toca desde afuera
        self.__simbolo = simbolo 

    @property
    def simbolo(self):# Property de solo lectura — se puede leer pero no modificar
        
        return self.__simbolo
    
    @abstractmethod
    def hacer_jugada(self, tablero: Tablero) -> int:# Contrato obligatorio — cada clase hija lo implementa
        
        pass


# CLASE HIJA 1 — Jugador controlado por humano
# Hereda símbolo de Jugador e implementa
# hacer_jugada() pidiendo input por consola
class JugadorHumano(Jugador):
    def __init__(self, simbolo):
        # Llama al constructor del padre para guardar el símbolo
        super().__init__(simbolo)

    def hacer_jugada(self, tablero) -> int: 
        # Loop infinito hasta que el usuario ingrese un valor válido
        
        while True:
            try:
                # Intenta convertir el input a entero
                jugada = int(input("Elije una casilla del 0 al 8:"))
                if 0 <= jugada <= 8:
                    return jugada
                else:
                    print("Elección invalida, intenta de nuevo")
            except ValueError:
                print("Ingresa de nuevo una opción del 0 al 8")



class BotFacil(Jugador):#  Bot que juega al azar
    def __init__(self, simbolo):
        super().__init__(simbolo)

    def hacer_jugada(self, tablero):
       
        casillas = tablero.get_casillas() # Obtiene copia segura del tablero — no toca el original
        
        libres = [i for i, valor in enumerate(casillas) if valor == " "]# Filtra solo las posiciones que están vacías
        
        return random.choice(libres)# Elige una posición libre al azar


# CLASE HIJA 3 — Bot con lógica de decisión
# Sigue 5 prioridades antes de elegir una casilla:
# 1) ganar, 2) bloquear, 3) centro, 4) esquina, 5) azar

class Botinteligente(Jugador):
    def __init__(self, simbolo):
        super().__init__(simbolo)

    def hacer_jugada(self, tablero):
        casillas = tablero.get_casillas()
        libres = [i for i, valor in enumerate(casillas) if valor == " "]

        # PRIORIDAD 1 — ¿Puedo ganar en este turno?
        # Simula su jugada en cada posición libre
        for posicion in libres:
            copia = tablero.get_casillas()
            copia[posicion] = self.simbolo
            if self.__simular_ganador(copia, self.simbolo):
                return posicion
        
        # PRIORIDAD 2 — ¿El rival puede ganar en su próximo turno?
        # Si puede, bloquea esa posición antes de que juegue
        rival = "O" if self.simbolo == "X" else "X"
        for posicion in libres:
            copia = tablero.get_casillas()
            copia[posicion] = rival
            if self.__simular_ganador(copia, rival):
                return posicion
        
        # PRIORIDAD 3 — El centro es la casilla más estratégica
        if casillas[4] == " ":
            return 4
        
        # PRIORIDAD 4 — Las esquinas son las segundas más estratégicas
        esquinas = [0, 2, 6, 8]
        esquinas_libres = [e for e in esquinas if casillas[e] == " "]
        if esquinas_libres:
            return random.choice(esquinas_libres)
        
        # PRIORIDAD 5 — Si no hay mejor opción, elige al azar
        return random.choice(libres)

    def __simular_ganador(self, casilla: list, simbolo: str) -> bool:
        # Verifica si alguna combinación ganadora está completa
        # sin necesidad de tocar el tablero real
        combinaciones = [[0,1,2], [3,4,5], [6,7,8],
                         [0,3,6], [1,4,7], [2,5,8],
                         [0,4,8], [2,4,6]]
        
        for combo in combinaciones:
            if casilla[combo[0]] == simbolo and \
               casilla[combo[1]] == simbolo and \
               casilla[combo[2]] == simbolo:
                return True
        return False
        
            
    