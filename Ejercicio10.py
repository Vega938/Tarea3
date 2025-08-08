#Alan Humberto Vega Millan 250169



mayor = None

for i in range (151):
    n = int(input(f"Ingrese 150 números, {i + 1 }\n"))

    if mayor is None or n > mayor:
     mayor = n 


print(f"El número más grande es {mayor}")





