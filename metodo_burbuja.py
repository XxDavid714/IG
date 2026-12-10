def metodo_burbuja(lista):
    n = len(lista)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista


numeros = [64, 34, 25, 12, 22, 11, 90]

print('Lista original:', numeros)
print('Lista ordenada:', metodo_burbuja(numeros))2
