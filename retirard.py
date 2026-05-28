class Retirar():

    def __init__(self, nombre, id_banco, direccion, telefono):
        self.nombre = nombre
        self.id_banco = id_banco
        self.direccion = direccion
        self.telefono = telefono

    def retirardinero(self, dineraretirar):
        dineraretirar = input("Ingrese el monto a retirar: ")
        dineraretirar = float(dineraretirar)
        if dineraretirar <= 0:
            print("El monto a retirar debe ser mayor que cero.")
        else:
            print(
                f"Se ha retirado {dineraretirar} de la cuenta del banco {self.nombre}.")
