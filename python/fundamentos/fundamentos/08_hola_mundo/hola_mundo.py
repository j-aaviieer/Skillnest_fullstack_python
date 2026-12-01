# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
mensaje = "Hola, mundo"
print(mensaje)




# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
print("Hola,", nombre)


# b) Usando +
print("Hola, " + (nombre))




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
print("Hola", numero, "!")


print("Hola " + str(numero) + "!")
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
print("Me encanta comer {} e {}".format(comida1, comida2))


# b) Con f-string
print(F"Me encanta comer {comida1} e {comida2}")




# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
print(F"Me encanta comer {comida1.upper()} e {comida2.upper()}")

#Desafio extra:
#Crear una lista con las letras separadas de la palabra
#"Parangaricutirimicuaro"
#Crear 4 variables con palabras utilizando las letras
#De esta lista {Utilizando posiciones}.
#Uniendolas en una frase final
#Ejemplo: "Acuario"

Letra = ["P", "a", "r", "a", "n", "g", "a", "r", "i", "c", "u", "t",
                "i", "r", "i", "m", "i", "c", "u", "a", "r", "o"]

#Pana
palabra1 = Letra[0] + Letra[1] + Letra[4] + Letra[3]
print(palabra1)

#Acuario
palabra2 = Letra[1].upper() + Letra[9] + Letra[18] + Letra[1] + Letra[2] + Letra[8] + Letra[21]
print(palabra2)

#Rio
palabra3 = Letra[2].upper() + Letra[8] + Letra[21]
print(palabra3)

#Cortar
palabra4 = Letra[9].upper() + Letra[21] + Letra[2] + Letra[11] + Letra[1] + Letra[20]
print(palabra4)