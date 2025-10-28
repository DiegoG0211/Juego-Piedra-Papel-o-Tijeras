from tkinter import N


intentos = 0
intentos_maximos = 3

while intentos < intentos_maximos:

    nombre1 = input("Jugador1, ¿cual es tu nombre? ")
    nombre2 = input("Jugador2, ¿cual es tu nombre? ") 


    jugador1 = input ("Hola  ¿Que elijes? ¿Piedra, Papel o Tijeras? ").lower()
    jugador2 = input ("Hola  ¿Que elijes? ¿Piedra, Papel o Tijeras? ").lower()


    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "tijeras" and jugador2 == "papel"
    condicion3 = jugador1 == "papel" and jugador2 == "piedra"


    if jugador1 == jugador2:
        print("¡Es un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("GANASTE" , nombre1)
    else:
        print("GANASTE" , nombre2)

    intentos += 1
