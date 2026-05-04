from random import randint

nombre = input("¿Cuál es tu nombre? ")
print("¡Hola, " + nombre + "! Bienvenido al juego de adivinar el número.")
print("Estoy pensando en un número entre 1 y 100. ¿Puedes adivinar cuál es?")
print("Tienes 8 intentos para adivinar el número secreto. ¡Buena suerte!")

numero_secreto = randint(1, 100)
intentos = 0 
adivinado = False

while intentos < 8 and not adivinado:
	intento = int(input("Ingresa un intento: "))
	intentos += 1
	if intento < numero_secreto:
		print(f"El numero es demasiado bajo. Te quedan {8 - intentos} intentos. Intenta de nuevo: ")
	elif intento > numero_secreto:
		print(f"El numero es demasiado alto. Te quedan {8 - intentos} intentos. Intenta de nuevo: ")
	else: 
		adivinado = True
		print("¡Felicidades, " + nombre + "! Has adivinado el número en " + str(intentos) + " intentos.")

if not adivinado:
    print("Lo siento, " + nombre + ". No has adivinado el número. El número secreto era " + str(numero_secreto) + ". ¡Mejor suerte la próxima vez!")