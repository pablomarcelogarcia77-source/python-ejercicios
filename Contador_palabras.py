print("Voy a contar del 1 al 5:")
for numero in range(1, 6):
    print(numero)
    print("=== CALCULADORA SIMPLE ===")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = input("Elige una opción (1-4): ")
numero1 = int(input("Primer número: "))
numero2 = int(input("Segundo número: "))

if opcion == "1":
    resultado = numero1 + numero2
    print("Resultado:", resultado)
elif opcion == "2":
    resultado = numero1 - numero2
    print("Resultado:", resultado)
elif opcion == "3":
    resultado = numero1 * numero2
    print("Resultado:", resultado)
elif opcion == "4":
    resultado = numero1 / numero2
    print("Resultado:", resultado)
else:
    print("Opción no válida")
