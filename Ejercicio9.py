#Alan Humberto Vega Millan 250169



suma_posi = 0
suma_nega = 0 
cont_posi = 0 
cont_nega = 0 


for i in range (100):
    num = int (input("Ingrese un número positivo o negativo\n"))

    if num < 0:
        suma_nega+=num
        cont_nega+=1 
        prom_nega =0
    
    elif num > 0:
        suma_posi+=num  
        cont_posi+=1
        prom_posi = 0

if cont_nega == 0:
    print ("No hay números negativos")

else:
    prom_nega = suma_nega / cont_nega
    print (f"El promedio de negativos es {prom_nega}")

if cont_posi == 0:
    print ("No hay números positivos")

else:
    prom_posi = suma_posi / cont_posi
    print(f"El promedio de numeros postivos es de {prom_posi}")


    
        

    