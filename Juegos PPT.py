nombre1 = input("Jugador1, ¿cual es tu nombre? ")
nombre2 = input("Jugador2, ¿cual es tu nombre? ") 


jugador1 = input("Hola , Nombre1 ! ¿Que elijes? ¿Piedra, Papel o Tijeras? ").lower()
jugador2 = input("Hola Jugador2 ! ¿Que elijes? ¿Piedra, Papel o Tijeras? ").lower()

if jugador1 == jugador2:
    print("¡Es un empate!")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "tijeras" and jugador2 == "papel") or (jugador1 == "papel" and jugador2 == "piedra"):
    print("GANASTE" , nombre1)
else:
    print("GANASTE" , nombre2)
