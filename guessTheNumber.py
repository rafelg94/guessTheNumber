import random

numero = random.randint(1,5)
print("Vamos a jugar. He pensado un número del 1 al 5, adivínalo. Tienes tres intentos.")

for intentos in range(3):
    print("Prueba un número.")
    guess = int(input("> "))

    if guess == numero:
        if intentos == 0:
            print("\n¡Has acertado el número a la primera!")
        else:
            print("\nHas acertado el número en " + str(intentos + 1) + " intentos.")
        break
    elif guess < numero:
        print("Tu número es más bajo que el correcto.\n")
    elif guess > numero:
        print("Tu número es más alto que el correcto.\n")

input("\nSe acabó el juego. Pulsa Enter para salir.")
