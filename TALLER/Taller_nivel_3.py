import random

#Ejercicio 21
numeros = [random.randint(1, 100) for _ in range(10)]
print("Lista de numeros:", numeros)
mayor = numeros[0]
for num in numeros:
    if num > mayor:
        mayor = num
print("El numero mayor es:", mayor)

#Ejercicio 22
numeros = [random.randint(1, 100) for _ in range(10)]
print("Lista de numeros:", numeros)
n = len(numeros)
for i in range(n):
    for j in range(0, n-i-1):
        if numeros[j] > numeros[j+1]:
            numeros[j], numeros[j+1] = numeros[j+1], numeros[j]
print("Lista ordenada:", numeros)

#Ejercicio 23
numeros = [random.randint(1, 10) for _ in range(15)]
print("Lista de numeros:", numeros)
sin_duplicados = []
for num in numeros:
    if num not in sin_duplicados:
        sin_duplicados.append(num)
print("Lista sin duplicados:", sin_duplicados)

#Ejercicio 24
nombres = ["Ana", "Luis", "Carlos", "Beatriz", "Diana"]
print("Lista original:", nombres)
n = 0
for _ in nombres:
    n += 1  
for i in range(n):
    menor = i
    for j in range(i+1, n):
        if nombres[j] < nombres[menor]:
            menor = j
    nombres[i], nombres[menor] = nombres[menor], nombres[i]
print("Lista ordenada:", nombres)

#Ejercicio 25
numeros = [random.randint(1, 100) for _ in range(5)]
sum = 0
for num in numeros:
    sum += num
print("La suma de los numeros es:", sum)

#Ejercicio 26
lista_1 = [random.randint(1, 50) for _ in range(5)]
lista_2 = [random.randint(1, 50) for _ in range(5)]
lista_suma = []
for i in range(5):
    lista_suma.append(lista_1[i] + lista_2[i])  
print("Listas unidas:", lista_suma)

#Ejercicio 27
frase = input("Ingrese una frase: ")
palabras = frase.split()
num_palabras = len(palabras)
print("El numero de palabras es:", num_palabras)

#Ejercicio 28
palabra = input("Ingrese una palabra: ")
palindromo = True
for i in range(len(palabra) // 2):
    if palabra[i] != palabra[len(palabra) - 1 - i]:
        palindromo = False
        break
if palindromo:
    print("La palabra es un palindromo")
else:
    print("La palabra no es un palindromo")

#Ejercicio 29
cuadrados = [i**2 for i in range(1, 11)]
print("Cuadrados de los numeros del 1 al 10:", cuadrados)

#Ejercicio 30: Encuentra el segundo numero mayor en una lista de numeros.
numeros = [random.randint(1, 100) for _ in range(10)]
print("Lista de numeros:", numeros)
mayor = segundo_mayor = float('-inf')
for num in numeros:
    if num > mayor:
        segundo_mayor = mayor
        mayor = num
    elif mayor > num > segundo_mayor:
        segundo_mayor = num
print("El segundo numero mayor es:", segundo_mayor)