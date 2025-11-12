

import random


numero_sercreo = random.randint(0,101)
adivinado = False

print("HOLA")

while not adivinado:
    numero = int(input("Introduce un numero del 0 al 100: ")) #ToDo castear

    if numero == numero_sercreo:
        print("Ganaste")
        adivinado = True
    elif numero < numero_sercreo:
        print("El numero es mayor")
    else:
        print("El numero es menor")