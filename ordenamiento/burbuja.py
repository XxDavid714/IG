from abc import ABC, abstractmethod


class OrdenadorBase(ABC):
    @abstractmethod
    def ordenar(self, lista): ...


class Burbuja(OrdenadorBase):
    def __init__(self):
        self.comparaciones = 0

    def ordenar(self, lista):
        lista = list(lista)
        n = len(lista)
        for i in range(n - 1):
            for j in range(n - 1 - i):
                self.comparaciones += 1
                if lista[j] > lista[j + 1]:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]
        return lista


class ListaNumeros:
    def __init__(self, datos, ordenador: OrdenadorBase):
        self.datos = datos
        self.ordenador = ordenador  # inyectado

    def ordenar(self):
        return self.ordenador.ordenar(self.datos)


b = Burbuja()
print(ListaNumeros([5, 3, 8, 4, 2], b).ordenar())  # [2, 3, 4, 5, 8]
print(b.comparaciones)                             # 10
