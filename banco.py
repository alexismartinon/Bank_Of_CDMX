class Banco:

    def __init__(self, nombre, id_banco, direccion, telefono):
        self.nombre = nombre
        self.id_banco = id_banco
        self.direccion = direccion
        self.telefono = telefono

    def __str__(self):
        return f"Nombre: {self.nombre}, ID: {self.id_banco}, Dirección: {self.direccion}, Teléfono: {self.telefono}"

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"ID: {self.id_banco}")
        print(f"Dirección: {self.direccion}")
        print(f"Teléfono: {self.telefono}")
