#Alan Humberto Vega Millan 250169


aprobados= 0
excelentes = 0

promedio = 0 

for i in range (2):
    name = (input(f"\nIngrese el nombre {i+1}\n"))
    calf1 = float(input (f"\nIngrese la calificación 1\n"))
    calif2 =float (input (f"\nIngrese la calificación 2\n"))
    calif3 = float(input (f"\nIngrese la calificación 3\n"))


    promedio = float (calf1 + calif2 + calif3)/3

    estado = "aprobado" if promedio>=60 else "reprobado"

    if promedio >= 60:
        aprobados+=1

    if promedio >=80:
        excelentes +=1


    print (f"Nombre del alumno {name}")
    print (f"Calificaciones {calf1}, {calif2}, {calif3}")
    print (f"Promedio de la materia {promedio}")
    print (f"Estado de su calificacion {estado}")


print (f"Alumnos aprobados {aprobados}")
print (f"Alumnos excelentes { excelentes}")


   






