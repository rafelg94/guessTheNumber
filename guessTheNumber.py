import random, sys

numero = random.randint(1,5)
print("Vamos a jugar. He pensado un número del 1 al 5, adivínalo. Tienes tres intentos.")

for i in range(3):
    print("Prueba un número.")
    guess = int(input(">"))
    if guess == numero:
        print("\n¡Acertaste el número!\n")
        break
    else:
        print("Lo siento, bro. " + str(guess) + " no es el número.\n")

print("Se acabó el juego. Pulsa Enter para salir.")
input()