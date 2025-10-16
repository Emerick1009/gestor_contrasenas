import random
import string

def generar_contrasena(longitud):
	caracteres = string.ascii_letters + string.digits + string.punctuation
	contrasena = ''.join(random.choice(caracteres) for i in range(longitud))
	return contrasena

def guardar_contrasena(servicio, usuario, contrasena):
	with open("contrasenas_guardadas.txt", "a") as archivo:
		archivo.write(f"{servicio} | {usuario} | {contrasena}\n")

print("=== Gestor de Contraseñas ===")
servicio = input("¿para que servicio es la contraseña? (ej. Gmail, Discord): ")
usuario = input("Usuario o correo asociado: ")
longitud = int(input("¿De cuantos caracteres la contraseña?: "))

contrasena = generar_contrasena(longitud)
print(f"\nTu contaseña para {servicio} es: {contrasena}")

guardar_contrasena(servicio, usuario, contrasena)
print ("contraseña guardada en 'contrasenas_guardadas.txt'")
