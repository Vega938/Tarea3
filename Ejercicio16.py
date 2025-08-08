#Alan Humberto Vega Millan 250169

prom_hom = 0
prom_muj = 0
conta_hombre = 0 
conta_Mujer = 0 
sumahombre = 0 
sumamujer = 0

for i in range (3):
    

    sexo = (input("\nIngrese (H) si es hombre; (M) si es mujer\n")) . capitalize()

    edad = int (input(f"\nIngrese la edad del niño {i + 1}\n"))

    if sexo == "H":
        conta_hombre +=1
        sumahombre +=edad

    if sexo == "M":
        conta_Mujer +=1
        sumamujer+=edad 
    

prom_hom = sumahombre / conta_hombre
prom_muj = sumamujer / conta_Mujer
promediototal = (sumahombre + sumamujer)/6

print ("___________________________________________________________________________________________________________________________________")
print (f"\nLa cantidad de hombres es {conta_hombre}\n")
print (f"\n La cantidad de mujeres es {conta_Mujer}\n")

print (f"El promedio de hombres es {prom_hom}\n")
print (f"El promedio de mujeres es {prom_muj}\n")


