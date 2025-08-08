#Alan Humberto Vega Millan 250169
peso_niño = 0
peso_joven = 0
peso_adulto = 0 
peso_Viejo = 0 

conteo_niño = 0 
conteo_joven = 0
conteo_adulto = 0 
conteo_viejo = 0

#Niños 0 ­ 12
#Jóvenes 13 ­ 29
#Adultos 30 ­ 59
#Viejos 60 en adelante


for i in range (1):
    edad = int (input (f"Ingrese la edad {i+1}"))
    peso = float (input(f"Ingrese el peso {i + 1 }"))    

    if edad >= 0 and edad <= 12:
        peso_niño += peso
        cont_niño += 1

    elif edad >= 13 and edad <= 29:
        peso_jovenes += peso
        cont_jovenes += 1

    elif edad >= 30 and edad <= 59:
        peso_adultos += peso
        cont_adultos += 1

    elif edad >= 60:
        peso_viejos += peso
        cont_viejos += 1

    else:
        print("Edad inválida")

def promedio(peso_total, contador):
    return peso_total / contador if contador > 0 else 0


print(f"Promedio de peso Niños: {promedio(peso_niño, cont_niño)} kg")
print(f"Promedio de peso Jóvenes: {promedio(peso_jovenes, cont_jovenes)} kg")
print(f"Promedio de peso Adultos: {promedio(peso_adultos, cont_adultos)} kg")
print(f"Promedio de peso Viejos: {promedio(peso_viejos, cont_viejos)} kg")

   