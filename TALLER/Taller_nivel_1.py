#Ejercicio 1
print("Hola, Mundo!")

#Ejercicio 2
nombre = input("Ingrese su nombre: ")
print("Hola,", nombre)

#Ejercicio 3
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
suma = num1 + num2
print("La suma es:", suma)

#Ejercicio 4
base = float(input("Ingrese la base del rectangulo: "))
altura = float(input("Ingrese la altura del rectangulo: "))
area = base * altura/2
print("El area del rectangulo es:", area)

#Ejercicio 5
celcius = float(input("Ingrese la temperatura en Celsius: "))
fahrenheit = (celcius * 9/5) + 32
print("La temperatura en Fahrenheit es:", fahrenheit)

#Ejercicio 6
num = int(input("Ingrese un numero: "))
if num % 2 == 0:
    print("El numero es par")
else:
    print("El numero es impar")

#Ejercicio 7
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
num3 = int(input("Ingrese el tercer numero: "))
if num1 >= num2 and num1 >= num3:
    print("El numero mayor es:", num1)
elif num2 >= num1 and num2 >= num3:
    print("El numero mayor es:", num2)
else:
    print("El numero mayor es:", num3)

#Ejercicio 8
num = int(input("Ingrese un numero: "))
res = num ** 2
print("El cuadrado del numero es:", res)

#Ejercicio 9
num = int(input("Ingrese un numero: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#Ejercicio 10
palabra = input("Ingrese una palabra: ")
invertida = ""
for letra in palabra:
    invertida = letra + invertida
print("La palabra invertida es:", invertida)