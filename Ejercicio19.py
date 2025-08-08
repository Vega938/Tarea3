#Alan Humberto Vega Millan 250169

conteomuje = 0 
conteohomb = 0 

for i in range (10):
    sexo = (input("\nIngrese (H) si es hombre y (M) si es mujer\n")) .capitalize()
    
    if sexo == "H":
        conteohomb+=1

    if sexo == "M":
        conteomuje+=1

print("\n______________________________________________________________________________________________________________________________________\n")

print (f"La cantidad de hombres es {conteohomb}")
print (f"La cantidad de mujeres es {conteomuje}")




print("\n______________________________________________________________________________________________________________________________________\n")
