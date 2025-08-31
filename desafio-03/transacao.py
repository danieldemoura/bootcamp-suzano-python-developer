from abc import ABC, abstractmethod

class Transacao(ABC):
    def __init__(self):
        self.valor = 0
    
    @abstractmethod
    def registrar(valor: float):
        pass


class Deposito(Transacao):
    def __init__(self):
        super().__init__()

    def registrar(valor: float):
        pass


class Saque(Transacao):
    def __init__():
        super.__init__()

    def registrar(self, valor: float):
        pass