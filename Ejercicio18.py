#Alan Humberto Vega Millan 250169

min = None 

for i in range (3):

    n = (input(f"\nIngrese el número {i+1}\n"))

    if min is None or min > n :     
        min = n 
        
print("\n______________________________________________________________________________________________________________________________________\n")
print (f"El menor de los digitos es {min}")

