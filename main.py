from banco import Banco
from clientes import clientes1
from retirard import Retirar
from depositar import Depositar
import json


# Crear objeto
banco1 = clientes1[0]

dep = Depositar(banco1.nombre, banco1.id_banco,
                banco1.direccion, banco1.telefono)

ret = Retirar(banco1.nombre, banco1.id_banco,
              banco1.direccion, banco1.telefono)


# menu principal

while True:

    print("\n1. Depositar")
    print("2. Retirar")
    print("3. Saldo")
    print("4. Mostrar información")
    print("5. Salir")

    try:
        input_usuario = int(input("Ingrese la opción: "))

        if input_usuario == 1:
            print("Has seleccionado Depositar")
            print(dep.depositar(0))
        elif input_usuario == 2:
            print("Has seleccionado Retirar")
            print(ret.retirardinero(0))
        elif input_usuario == 3:
            print("Has seleccionado Saldo")
            with open("proyecto_banco/saldos.json", "r") as archivo:
                saldos = json.load(archivo)
                print(
                    f"Saldo actual: {saldos} pesos con id {banco1.id_banco}")
        elif input_usuario == 4:
            print("Has seleccionado Mostrar información")
            banco1.mostrar_informacion()

        elif input_usuario == 5:
            print("Saliendo...")
            break

        else:
            print("Error: Debe ingresar un número válido.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")
