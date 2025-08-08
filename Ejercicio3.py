#Alan Humberto Vega Millan 250169



n =int(input("Ingrese el número de digitos que se sumarán\n"))

suma=0

for i in range (n):
    num = int (input(f"Ingrese el número {i+1} "))
    suma = suma + num   

print (f"La suma de los números que ingresaste es {suma}")