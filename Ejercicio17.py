#Alan Humberto Vega Millan 250169

max = None 

for i in range (3):
    n = int (input(f"\nIngrese el número {i+1}\n"))

    if max is None or max < n:
        max = n 

print ("\n______________________________________________________________________________________________________________________________________\n")
print (f"\nEl número más grande es {max}\n")