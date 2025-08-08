#Alan Humberto Vega Millan 250169

suma=0

n = int(input("Ingrese cuantos digitos va a sumar\n"))

for i in range (n):

    num=float(input("Ingrese el número\n"))    
    suma= (suma + num)

promedio = suma/n

print (f"El promedio de {n} números es: {promedio}")