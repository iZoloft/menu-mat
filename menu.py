# Menú Matemático
# Crear un programa que muestre un menú repetidamente hasta que el usuario decida salir.
# Opciones del menú
# ===== MENÚ =====
# 1. Contar del 1 al N
# 2. Mostrar números pares
# 3. Tabla de multiplicar
# 4. Salir
# ________________________________________
# Reglas
# Opción 1
# Pedir un número N y mostrar los números desde 1 hasta N.
# Ejemplo:
# Ingrese N: 5
# 1
# 2
# 3
# 4
# 5
# ________________________________________
# Opción 2
# Pedir un número N y mostrar todos los números pares desde 1 hasta N.
# Ejemplo:
# Ingrese N: 10
# 2
# 4
# 6
# 8
# 10
# ________________________________________
# Opción 3
# Pedir un número y mostrar su tabla de multiplicar del 1 al 10.
# Ejemplo:
# Ingrese número: 3

# 3 x 1 = 3
# 3 x 2 = 6
# ...
# ________________________________________
# Opción 4
# Terminar el programa mostrando:
# Programa finalizado
# ________________________________________
# Restricciones
# •	El menú debe repetirse usando while. 
# •	Las opciones deben trabajarse con if / elif. 
# •	Usar for y range donde corresponda. 
# •	Si el usuario ingresa una opción inválida, mostrar: 
# Opción no válida
# ________________________________________
# Desafío extra (opcional)
# Agregar una opción:
# 5. Sumar números del 1 al N
# Ejemplo:
# Ingrese N: 5
# La suma es: 15

import time, os
os.system("cls, clear")

numero = 0
opcion = 0
try:
    while numero < 1:
        numero = int(input("Ingrese número \n"))
        if numero < 1:
            print("Número debe ser entero positivo")
        while opcion < 1:
            opcion = int(input(f"Menú \n 1. Contar del 1 al {numero} \n 2. Mostrar números pares \n 3. Tabla de Multiplicar \n 4. Salir \n"))
            if opcion == 1:
                for x in range(1, numero + 1):
                    print(x)
                    opcion = -1
            elif opcion == 2:
                for x in range(1, numero +1):
                    if x % 2 == 0:
                        print(x)
                    opcion = - 2
            elif opcion == 3:
                for a in range (1,11):
                    multi = a * numero
                    print(f"{numero} x {a} = {multi}")
                    opcion = -3
            elif opcion == 4:
                print("Saliendo...")
                time.sleep(3)
                break
            else:
                print("Opcion debe ser del 1 al 4")
except:
    print("Valor debe ser numérico")