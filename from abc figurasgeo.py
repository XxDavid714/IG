from abc import Circulo, Rectangulo

rectangulo = Rectangulo("rojo", 10, 20)
circulo = Circulo("azul", 5)

print (f"El area del rectangulo es: {rectangulo.calcular_area()}")
print (f"El area del circulo es: {circulo.calcular_area()}")