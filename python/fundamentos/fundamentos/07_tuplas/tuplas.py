gato = ("Miu", 5, "persa", False)

gato = gato + ("4.1",)

numeros = (2, 10, 20, 5, 29)

#len(secuencia): devuelve la longitud (cantidad de elementos) de una secuencia.
print(numeros)
print("Longitud de tupla: ", len(numeros))
#max(secuencia): devuelve el valor más alto en una secuencia.
print("Numero mayor es: ", max(numeros))
#min(secuencia): devuelve el valor más bajo en una secuencia.
print("Numero menor es: ", min(numeros))
#sorted(secuencia): devuelve una secuencia ordenada.
numerosOrdenados = sorted(numeros)
print("Numeros ordenados: ", numerosOrdenados)
#sum(secuencia): devuelve la suma de los valores de la secuencia.
suma = sum(numeros)
print("La suma de numeros es: ", suma)

def suma_multiplicacion(x, y):
    suma = x + y
    multiplicacion = x * y
    return (suma, multiplicacion)

print(suma_multiplicacion(5,5))