"""
--------------------------- VARIABLES / TIPOS DE DATOS ---------------------------
En este taller aprenderás cómo crear variables, trabajar con diferentes tipos de datos.
"""

"""
--- Ejercicio 1 Variables---
Crea una variable llamada "mensaje". 
Asígnale el valor "¡Hola, Mundo!". 
Imprime el valor de la variable en la consola.
"""

mensaje = "¡Hola, Mundo!"
print(mensaje)



"""
--- Ejercicio 2 Variables---
Invoca la variable anterior llamada "mensaje". 
Reasígnale el valor "Hello world!". 
Imprime el valor de la variable en la consola.
Escribe en un comentario de línea lo que sucede.
"""
# Escribe tu código aquí

mensaje = "Hello World!"
print(mensaje)
# se cambia el valor de la variable mensaje

"""
--- Ejercicio 3 Tipos de datos---
Crea variables para cada uno de los siguientes tipos de datos y colecciones: string, int, float, 
bool, list, tuple, dicctionary and set. 
Imprime cada variable y el tipo de dato o colección que almacena en la consola.
"""
# Escribe tu código aquí
texto = "Hola"
numero_entero = 10
numero_decimal = 3.14
es_python = True

# Colecciones
lista = [1, 2, 3, 4]
tupla = ("manzana", "pera", "uva")
diccionario = {"nombre": "Ana", "edad": 25}
conjunto = {1, 2, 3, 4}

# Imprimir valor y tipo
print(texto, type(texto))
print(numero_entero, type(numero_entero))
print(numero_decimal, type(numero_decimal))
print(es_python, type(es_python))
print(lista, type(lista))
print(tupla, type(tupla))
print(diccionario, type(diccionario))
print(conjunto, type(conjunto))


