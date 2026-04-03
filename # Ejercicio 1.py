#Ejercicio 1 

# Nombre Cliente

while True:
    nombre = input("Ingrese su nombre: ")
    if nombre.isalpha():
        break
    else:
        print("El nombre debe contener solo letras. Por favor, inténtelo de nuevo.")

# Cantidad de Productos / Solo numeros y 0 para parar.

while True:
    cantidad_productos = input("Ingrese la cantidad de productos: ")
    if cantidad_productos.isdigit() and int(cantidad_productos) > 0:
        break
    else:
        print("La cantidad de productos debe ser un número entero positivo. Por favor, inténtelo de nuevo.")


# Precio
precios = []

for i in range(int(cantidad_productos)):
    while True:
        precio = input(f"Ingrese el precio del producto {i + 1}: ")
        
        if precio.isdigit() and int(precio) > 0:
            precios.append(int(precio))
            break
        else:
            print("El precio debe ser un número entero positivo. Por favor, inténtelo de nuevo.")

total = sum(precios)

# Descuento

while True:
    descuento = input("Tiene descuento? (S/N): ").lower()
    if descuento == 's':
        total_descuento = total * 0.9
    elif descuento == 'n':
        total_descuento = total
    break
    
ahorro = total - total_descuento

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_productos}")

for i in range(int(cantidad_productos)):
    print(f"Producto {i + 1}- Precio: {precios[i]} Descuento: (S/N) {descuento}")

print(f"Total sin descuentos: ${total}")
print(f"Total con descuento: ${total_descuento}")
print(f"Ahorro: ${ahorro}")

# Promedio

x = 3.14159
for x in cantidad_productos:
    promedio = total / int(cantidad_productos)
print(f"Promedio por producto: {promedio}")