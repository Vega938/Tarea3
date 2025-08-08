#Alan Humberto Vega Millan 250169



sumanega = 0 
sumaposi = 0 
conteonega = 0 
conteoposi = 0 
promedionega = 0 
promedioposi = 0


for i in range (5):
    n = float (input(f"\nIngrese el número {i +1}\n"))
    
    if n >=0: 
        sumaposi+=n
        conteoposi+=1

    if n < 0:
        sumanega+=n 
        conteonega+=1

promedionega = sumaposi / conteoposi
promedioposi = sumanega / conteonega

print("\n______________________________________________________________________________________________________________________________________\n")

print (f"El promedio de positivos es {promedioposi}")
print(f"El promedio de negativos es {promedionega}")
print (f"Los números postivos son {conteoposi}")
print(f"Los números negativos son {conteonega}")

print("\n______________________________________________________________________________________________________________________________________\n")



















