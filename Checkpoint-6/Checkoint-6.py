# Ejercicio práctico
# Clase usuario en Python

class Usuario:
    def __init__(self, nombre_usuario, contrasena):
        self.nombre_usuario = nombre_usuario
        self.contrasena = contrasena

    def mostrar_usuario(self):
        print(f"Usuario: {self.nombre_usuario}")
        print("Contraseña: ******") 
        # Ocultamos la contraseña por seguridad


# Crear un objeto (instancia de la clase)
usuario1 = Usuario("teresa123", "password_segura")

# Mostrar datos del usuario
usuario1.mostrar_usuario()

