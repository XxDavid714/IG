from abc import ABC, abstractmethod

from math import pi

class Figurageometrica(ABC):

        def __init__(self, color):
            self.color = color

      @abstractmethod

      def calcular_area(self):
          return 0



      class Circulo(Figurageometrica):

            def __init__(self, color, radio):
                super().__init__(color)
                self.radio = radio


            def calcular_area(self):
                return pi * (self.radio ** 2)


      class Rectangulo(Figurageometrica):

            def __init__(self, color, base, altura):
                super().__init__(color)
                self.base = base
                self.altura = altura

            def calcular_area(self):

                return self.base * self.altura