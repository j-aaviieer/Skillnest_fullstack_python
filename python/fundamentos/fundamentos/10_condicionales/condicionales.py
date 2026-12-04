#Condicionales If - Else.

num = int(input("Ingrese un número: "))   #tipo INT --> Numerico
if num > 20:   #Si
    print(f"El número {num} es mayor a 20")
else:          #Si no
    print(f"El número {num} es menor a 20")
'''
La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
Es decir que vamos a imprimir "Número menor a 20"
'''

num = 101
if num > 50:
    print("Número mayor a 50")
elif num > 100:
    print("Número mayor a 100")
else:
    print("Número menor a 10")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
'''
if num < 60:
    print("Número menor a 50")

#Condicion If - Elif - Else
#Calificaciones:
#Ingresar una calificacion y comprobar si es:
# sobresaliente > 6
# Aprobado > 4
# Reprobado < 4

calificacion = int(input("Ingrese la calificacion del estudiante: "))
if calificacion <= 7.0 and calificacion >= 6.0:
    print(f"¡La calificacion {calificacion} es sobresaliente!")
elif calificacion <= 6.0 and calificacion >= 4.0:
    print(f"La calificacion {calificacion} esta aprobado")
elif calificacion <= 4.0 and calificacion >= 1.0:
    print(f"La calificacion {calificacion} esta reprobado")
else:
    print("Ingrese una nota valida")




#No se cumple con la condicional, por lo que no se ejecuta el bloque de código