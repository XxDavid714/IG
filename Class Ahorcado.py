
class Ahorcado:
    def __init__(self, palabra, letras, intentos):
        self.palabra = palabra
        self.letras = letras
        self.intentos = intentos

    def jugar(self):
        while self.intentos > 0:
            resultado = ""

            for letra in self.palabra:
                if letra in self.letras:
                    resultado += letra
                else:
                    resultado += "_"

            print("\nPalabra:", resultado)
            print("Intentos restantes:", self.intentos)

            if resultado == self.palabra:
                print("¡Ganaste!")
                break

            letra = input("Escribe una letra: ").lower()

            if letra in self.letras:
                print("Ya usaste esa letra")
            elif letra in self.palabra:
                print("¡Correcto!")
                self.letras.append(letra)
            else:
                print("¡Incorrecto!")
                self.letras.append(letra)
                self.intentos -= 1

        if self.intentos == 0:
            print("Perdiste. La palabra era:", self.palabra)


juego = Ahorcado("unintep", [], 6)
juego.jugar()
