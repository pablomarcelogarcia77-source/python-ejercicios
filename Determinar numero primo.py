print("Determinar si un numero es primo o no")
numero = int(input("Ingrese un numero: "))
if numero < 2:
    print("El numero no es primo")
else:
    for i in range(2, numero):
        if numero % i == 0:
            print("El numero no es primo")
            break
    else:
        print("El numero es primo")
        45
        25
        