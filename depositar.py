class Depositar():

    def __init__(self, nombre, id_banco, direccion, telefono):
        self.nombre = nombre
        self.id_banco = id_banco
        self.direccion = direccion
        self.telefono = telefono

    def depositar(self, dineroadepositar):
        dineroadepositar = input("Ingrese el monto a depositar: ")
        dineroadepositar = float(dineroadepositar)
        if dineroadepositar <= 0:
            print("El monto a depositar debe ser mayor que cero.")
        else:
            print(
                f"Se ha depositado {dineroadepositar} en la cuenta del banco {self.nombre}.")
