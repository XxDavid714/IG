
palabra = "python"
letras = []
intentos = 6

while intentos > 0:
    resultado = ""

    for letra in palabra:
        if letra in letras:
            resultado += letra
        else:
            resultado += "_"

    print("\nPalabra:", resultado)
    print("Intentos restantes:", intentos)

    if resultado == palabra:
        print("¡Ganaste!")
        break

    letra = input("Escribe una letra: ").lower()

    if letra in letras:
        print("Ya usaste esa letra")
    elif letra in palabra:
        print("¡Correcto!")
        letras.append(letra)
    else:
        print("¡Incorrecto!")
        letras.append(letra)
        intentos -= 1

if intentos == 0:
    print("Perdiste. La palabra era:", palabra)
