#2. Verificador de Edad y Acceso
#Pide al usuario su año de nacimiento.
# Calcula su edad y muestra si es mayor de edad (18+).
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

añoNacimiento = int(input("Ingrese su año de nacimiento: "))
if añoNacimiento <= 2008:
    print(f"Usted es mayor de edad")
else:
    print(f"Usted es menor de edad, le faltan {añoNacimiento} año(s) para los 18")


añoActual = 2026
añoNacimiento = int(input("Ingrese su año de nacimiento: "))
edad = añoActual - añoNacimiento
añosFaltantes = 18 - edad
if edad >= 18:
    print(f"Usted tiene {edad} años. Es mayor de edad.")
else:
    print(f"Tienes {edad} años. Usted es menor de edad, le faltan {añosFaltantes} año(s) para los 18.")

#3. Calculadora de Descuentos
#Solicita el precio de un producto y la cantidad comprada.
# Si el total supera los $100, aplica un 15% de descuento.
# Muestra el subtotal, el descuento aplicado y el total final.



#4. Clasificador de Números
#Pide un número al usuario e indica si es:
#Positivo-Par, Positivo-Impar, Negativo-Par, Negativo-Impar o Cero.
