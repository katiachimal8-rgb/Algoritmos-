 # Suma de dos números
a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))
print("La suma es:", a + b)

# Promedio de tres números
x = float(input("Ingresa el primer número: "))
y = float(input("Ingresa el segundo número: "))
z = float(input("Ingresa el tercer número: "))
print("El promedio es:", (x + y + z) / 3)

# Número mayor
n1 = float(input("Ingresa el primer número: "))
n2 = float(input("Ingresa el segundo número: "))

if n1 > n2:
    print("El número mayor es:", n1)
elif n2 > n1:
    print("El número mayor es:", n2)
else:
    print("Los números son iguales")
