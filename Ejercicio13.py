#Alan Humberto Vega Millan 250169



kgt = float (input("\nIngrese el total de kg comprados\n"))
kgp = float (input("\nIngrese el precio por kg\n"))
preciof = kgt * kgp 
desc = 0.15

if kgt >= 10: 
    preciof = preciof *0.85
    print(f"El total con descuento es {preciof}")

else:
    print (f"El total es {preciof}")