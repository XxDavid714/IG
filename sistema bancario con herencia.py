class Cuenta:
    def __init__(self, numero_cuenta, titular, saldo):
        self.numero_cuenta = numero_cuenta
        self.titular = titular
        self.saldo = saldo
        self.historial = []

    def consultar_saldo(self):
        print(f"\nSaldo disponible: ${self.saldo:.2f}")

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            self.historial.append(f"Deposito: +${cantidad:.2f}")
            print("Deposito realizado correctamente.")
        else:
            print("La cantidad debe ser mayor que 0.")

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad debe ser mayor que 0.")
        elif cantidad > self.saldo:
            print("Saldo insuficiente.")
        else:
            self.saldo -= cantidad
            self.historial.append(f"Retiro: -${cantidad:.2f}")
            print("Retiro realizado correctamente.")

    def ver_historial(self):
        print("\n--- HISTORIAL DE TRANSACCIONES ---")

        if len(self.historial) == 0:
            print("No hay transacciones registradas.")
        else:
            for transaccion in self.historial:
                print(transaccion)

    def ver_datos(self):
        print("\n--- DATOS DE LA CUENTA ---")
        print("Tipo de cuenta:", self.tipo_cuenta())
        print("Numero de cuenta:", self.numero_cuenta)
        print("Titular:", self.titular)
        print(f"Saldo: ${self.saldo:.2f}")

    def tipo_cuenta(self):
        return "Cuenta general"


class CuentaCorriente(Cuenta):
    def tipo_cuenta(self):
        return "Cuenta Corriente"


class CuentaAhorros(Cuenta):
    def tipo_cuenta(self):
        return "Cuenta de Ahorros"


class CuentaNomina(Cuenta):
    def tipo_cuenta(self):
        return "Cuenta de Nomina"


    def iniciar_sesion():
    CONTRASENA = "777123"

    while True:

        print("             ")
        print("       SISTEMA BANCARIO")
        print("             ")
        print("Seleccione el tipo de cuenta:")
        print("1. Cuenta Corriente")
        print("2. Cuenta de Ahorros")
        print("3. Cuenta de Nomina")
        print("4. Salir")

        opcion = input("Opcion: ")

        if opcion == "4":
            print("Gracias por usar el sistema.")
            return None

        if opcion not in ["1", "2", "3"]:
            print("Opcion incorrecta.")
            continue

        contrasena = input("Ingrese la contrasena: ")

        if contrasena != CONTRASENA:
            print("Contrasena incorrecta, intente de nuevo.")
            continue

        if opcion == "1":
            return CuentaCorriente(1001, "David Manrique", 10000)
        elif opcion == "2":
            return CuentaAhorros(2001, "David Manrique", 15000)
        elif opcion == "3":
            return CuentaNomina(3001, "David Manrique", 8000)


def mostrar_menu(cuenta):
    while True:
        print("\n          ")
        print("            MENU PRINCIPAL")
        print("            ")
        print("Tipo:", cuenta.tipo_cuenta())
        print("Numero de cuenta:", cuenta.numero_cuenta)
        print("Titular:", cuenta.titular)
        print(f"Saldo: ${cuenta.saldo:.2f}")
        print("------------------------------------")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Ver historial de transacciones")
        print("5. Ver datos de la cuenta")
        print("6. Salir")
        print("------------------------------------")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            cuenta.consultar_saldo()

        elif opcion == "2":
            try:
                cantidad = float(input("Cantidad a depositar: $"))
                cuenta.depositar(cantidad)
            except ValueError:
                print("Debe ingresar un numero valido.")

        elif opcion == "3":
            try:
                cantidad = float(input("Cantidad a retirar: $"))
                cuenta.retirar(cantidad)
            except ValueError:
                print("Debe ingresar un numero valido.")

        elif opcion == "4":
            cuenta.ver_historial()

        elif opcion == "5":
            cuenta.ver_datos()

        elif opcion == "6":
            print("Sesion finalizada.")
            break

        else:
            print("Opcion incorrecta. Intente de nuevo.")


cuenta_seleccionada = iniciar_sesion()

if cuenta_seleccionada is not None:
    mostrar_menu(cuenta_seleccionada)
