class Mensajes:
    def __init__(self, Contenido,Remitente,Destinatario):
        self.Contenido = Contenido
        self.Remitente = Remitente
        self.Destinatario = Destinatario

    def Mostrar_mensaje(self):
        print (f"El contenido {self.Contenido}{self.Remitente}{self.Destinatario}")


Mensaje1= Mensajes("Recibo", "David", "Laura")
Mensaje1.Mostrar_mensaje()


def menu():
    opcion = 0
    mensaje = None  

    while opcion != 3:
        print("\n===== MENÚ =====")
        print("1. Enviar mensaje")
        print("2. Observar mensaje")
        print("3. Salir")

        try:
            opcion = int(input("Seleccione la opción: "))
        except ValueError:
            print(" Por favor ingresa un número válido")
            continue

        if opcion == 1:
            print("\n--- Enviar nuevo mensaje ---")
            contenido = input("Escribe el contenido: ")
            remitente = "David"
            destinatario = "Laura"
            mensaje = Mensajes(contenido, remitente, destinatario)
            print(" Mensaje enviado correctamente!")

        elif opcion == 2:
            if mensaje is None:
                print(" No hay ningún mensaje enviado aún")
            else:
                mensaje.mostrar_mensaje()

        elif opcion == 3:
            print(" Saliendo del programa...")

        else:
            print(" Opción no válida, intenta nuevamente")


if __name__ == "__main__":
    menu()
