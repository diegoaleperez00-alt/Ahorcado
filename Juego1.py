Vidas = 6
import random
Listadeletra = []
Letrasadivinadas = []

print("Bienvenido al Ahorcado")
dificultad = input("Escriba su nivel de dificultad (Fácil - Normal - Difícil): ")


if dificultad == "Fácil" or dificultad == "fácil":
    archivo = open("palabrasfaciles.txt", "r")
    palabrasjuego = archivo.read().splitlines()
    palabrasecreta = random.choice(palabrasjuego)
    for Separacion in palabrasecreta:
        Listadeletra.append(Separacion)
    archivo.close()
elif dificultad == "Normal" or dificultad == "normal":
    archivo = open("palabrasnormales.txt", "r")
    palabrasjuego = archivo.read().splitlines()
    palabrasecreta = random.choice(palabrasjuego)
    for Separacion in palabrasecreta:
        Listadeletra.append(Separacion)
    archivo.close()
elif dificultad =="Difícil" or dificultad == "difícil":
    archivo = open("palabrasdificiles.txt", "r")
    palabrasjuego = archivo.read().splitlines()
    palabrasecreta = random.choice(palabrasjuego)
    for Separacion in palabrasecreta:
        Listadeletra.append(Separacion)
    archivo.close()
elif True:
    print("Error de tipeo, intente nuevamente.")
    exit()




print("")

print(f"Ha seleccionado {dificultad}")




print("")

while Vidas > 0 or "_" not in Mostrador:
    
    Mostrador = []

    for letra in Listadeletra:
        if letra not in Letrasadivinadas:
            Mostrador += "_"
        else: Mostrador += letra + ""
    
    print(f"ADIVINAR: {Mostrador}")
    print("")
    print(f"Vidas restantes: {Vidas} ")
    eleccion = input("Escriba una letra: ")

    if eleccion in Listadeletra:
        Letrasadivinadas += eleccion
        print("")
        print(f"Correcto! la letra {eleccion} está.")
    elif True: 
        print("")
        print("La letra no es correcta, pierdes una vida") 
        Vidas -= 1
        print("")

    Mostrador = ""
    for letra in Listadeletra:
        if letra not in Letrasadivinadas:
            Mostrador += "_"
        else: Mostrador += letra + ""
    if "_" not in Mostrador:
        break

    

    
print("")
print("")

if Vidas == 0:
    print(f"Has perdido. La palabra era {palabrasecreta}. Intenta nuevamente.")
else: print(f"Felicitaciones! Has ganado el juego! La palabra era {palabrasecreta}")




