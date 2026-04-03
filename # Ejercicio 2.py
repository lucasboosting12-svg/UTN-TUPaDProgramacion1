# Ejercicio 2 

usuario_correcto = "alumno"
contrasena_correcta = "python123"
estado = "Inscripto"
mensaje = "Tu esfuerzo de hoy es el éxito de mañana"
acceso = False

# Intentos de inicio de sesión

for i in range(3):
    usuario = input("Ingrese su nombre de usuario: ")
    contrasena = input("Ingrese su contraseña: ")
    intentos = 1 + i

    if usuario == usuario_correcto and contrasena == contrasena_correcta:
        print(f"Intento {intentos}/3 Usuario: {usuario}")
        print(f"Clave: {contrasena}")
        print(f"Acceso concedido.")
        print("¡Bienvenido!")
        acceso = True
        break
    else:
        if intentos > 0:
            print(f"Intento {intentos}/3 Usuario: {usuario}")
            print(f"Clave: {contrasena}")
            print(f"Error: credenciales inválidas.")
        else:
            print("Cuenta bloqueada, no quedan intentos.")

# Menu
if acceso:

    while True:
     print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
     opcion = input("Seleccione una opción: ")

     if not opcion.isdigit():
        print("Ingrese un número válido")
        continue

     opcion = int(opcion)

     if opcion == 1:
        print(estado)

     elif opcion == 2:
        cambiar_clave = input("¿Desea cambiar su contraseña? (s/n): ").lower()
        
        if cambiar_clave == "s":
            nueva_contrasena = input("Ingrese su nueva contraseña: ")
            confirmacion = input("Confirme su nueva contraseña: ")
            if nueva_contrasena == confirmacion:
                contrasena_correcta = nueva_contrasena
                print("Contraseña actualizada correctamente.")

            if len(nueva_contrasena) < 6:
                print(f"Opción: {opcion}")
                print(f"Nueva clave: {nueva_contrasena}")
                print(f"Error: La contraseña debe tener al menos 6 caracteres.")
                continue

        else:
            print("No se realizó ningún cambio.")

     elif opcion == 3:
        print(mensaje)

     elif opcion == 4:
        print("Nos vemos!")
        break

     else:
        print("Opción fuera de rango")

        # UTN GITHUB