#Alan Humberto Vega Millan 250169

sumaContaminantes = 0
max = None
min = None
contapuntos = 0 

for i in range (2):
    print (f"\nCarro #{i+1}\n")
    puntos = int(input(f"\nNúmero de puntos del carro {i + 1} en prueba de contaminación\n"))

    sumaContaminantes +=puntos

    if max is None or puntos > max:
        max = puntos 

    if min is None or puntos < min: 
        min = puntos 


promedio = sumaContaminantes / 2

print("_________________________________________________________________________________________________________________")

print (f"\nEl promedio es de {promedio}\n")
print (f"\nEl min es {min}\n")
print (f"\nEl max es {max}\n")

print ("________________________________________________________________________________________________________________")



    


