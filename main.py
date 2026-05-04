from dominio.jugador import JugadorHumano, BotFacil, Botinteligente
from motor.juego import Juego

# Punto de entrada — solo se ejecuta si corrés este archivo directamente Todo lo que está acá es configuración, no lógica de juego
if __name__ == "__main__":

    # Menú de selección de modo de juego
    print("1. Humano vs Bot Facil")
    print("2. Humano vs Bot Inteligente")
    opcion = input("Elegí una opción: ")

    # Crea los jugadores según la opción elegida
    if opcion == "1":
        p1 = JugadorHumano("X")  # humano con símbolo X
        p2 = BotFacil("O")       # bot aleatorio con símbolo O
    elif opcion == "2":
        p1 = JugadorHumano("X")    # humano con símbolo X
        p2 = Botinteligente("O")   # bot con lógica de decisión con símbolo O

    # Instancia el juego pasándole los jugadores y arranca la partida
    Juego(p1, p2).jugar()