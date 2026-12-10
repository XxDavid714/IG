from abc import ABC, abstractmethod

class MetodoPago(ABC):

    def __init__(self, monto):
        self.monto = monto

    @abstractmethod
    def procesar_pago(self):
        pass


class TarjetaCredito(MetodoPago):

    def __init__(self, monto):
        super().__init__(monto)

    def procesar_pago(self):
        

class Transferencia(MetodoPago):

    def __init__(self, monto):
        super().__init__(monto)

    def procesar_pago(self):
       
class Efectivo(MetodoPago):

    def __init__(self, monto):
        super().__init__(monto)

    def procesar_pago(self):
       



tarjeta = TarjetaCredito(100000)
transferencia = Transferencia(50000)
efectivo = Efectivo(20000)

tarjeta.procesar_pago()
transferencia.procesar_pago()
efectivo.procesar_pago()