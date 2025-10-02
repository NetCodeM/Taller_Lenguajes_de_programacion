#Ejercicio 11: Pide la edad y determina si es mayor o menor de edad.
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Es mayor de edad")
else:
    print("Es menor de edad")

#Ejercicio 12: Calcula el factorial de un numero.
num = int(input("Ingrese un numero: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print("El factorial de", num, "es:", factorial)

#Ejercicio 13: Pide 5 numeros y muestra el promedio.
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
num3 = int(input("Ingrese el tercer numero: "))
num4 = int(input("Ingrese el cuarto numero: "))
num5 = int(input("Ingrese el quinto numero: "))
promedio = (num1 + num2 + num3 + num4 + num5) / 5
print("El promedio es:", promedio)

#Ejercicio 14: Pide un numero y muestra todos los pares desde 1 hasta ese numero.
num = int(input("Ingrese un numero: "))
for i in range(1, num + 1):
    if i % 2 == 0:
        print(i)

#Ejercicio 15: Pide una letra y determina si es vocal o consonante.
vocales =['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
letra = input("ingrese una letra: ")
if letra in vocales:
    print("La letra es una vocal")
else:
    print("La letra es una consonante")

#Ejercicio 16: Imprime los primeros 20 numeros de la serie Fibonacci.
a, b = 0, 1
for i in range(20):
    print(a)
    a, b = b, a + b

#Ejercicio 17: Pide un numero y verifica si es primo.
num = int(input("Ingrese un numero: "))
if num <= 0:
    print("Digite un numero positivo")
else:
    es_primo = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo and num != 1:
        print("El numero es primo")
    else:
        print("El numero no es primo")

#Ejercicio 18: Genera una lista con los numeros del 1 al 100 y muestra solo los multiplos de 5.
multiplos_de_5 = [i for i in range(1, 101) if i % 5 == 0]
print("Multiplos de 5 del 1 al 100:", multiplos_de_5)

#Ejercicio 19: Cuente cuantas voales tiene una palabra ingresada.
vocales =['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
palabra = input("Ingrese una palabra: ")
cont = 0
for letra in palabra:
    if letra in vocales:
        cont += 1
print("La palabra tiene", cont, "vocales")

#Ejercicio 20: Simula una calculadora (Suma, Resta, Multiplicacion, Division).
operacion = input("Ingrese la operacion: \n1. Suma\n2. Resta\n3. Multiplicacion\n4. Division\n")
num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))

if operacion == '1':
    print("La suma es:", num1 + num2)
elif operacion == '2':
    print("La resta es:", num1 - num2)
elif operacion == '3':
    print("La multiplicacion es:", num1 * num2)
elif operacion == '4':
    if num2 != 0:
        print("La division es:", num1 / num2)
    else:
        print("Error: Division por cero")
else:
    print("Operacion no valida")