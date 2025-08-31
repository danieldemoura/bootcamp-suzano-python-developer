class Conta:
    def __init__ (self, numero: int, agencia: str, cliente):
        self._saldo = 0
        self._numero = numero
        self._agencia = agencia
        self._cliente = cliente
        self._historico = ""

    def saldo(self) -> float:
        print(f"Saldo total disponível: R$ {self._saldo:.2f}")
        return self._saldo

    @classmethod
    def nova_conta(self, cliente, numero: int):
        pass

    def sacar(self, valor: float) -> bool:
        saldo_suficiente_saque = valor <= self._saldo

        if  saldo_suficiente_saque:
            self._saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso")
            return True
        else:
            print("Não é possível sacar o valor informado por saldo insuficente em conta")
            return False

    def depositar(self, valor: float) -> bool:
        valor_minimo_aceitavel = valor > 0

        if valor_minimo_aceitavel:
            self._saldo += valor
            print("Depósito realizado com sucesso")
            return True
        else:
            print("Você só pode depositar valores acima de R$ 0 Reais")
            return False
        

class Conta_Corrente(Conta):
    def __init__(self, limite: float, numero_saque: int, limite_saques: int, numero: int, agencia: str, cliente):
        self.limite = limite # Valor máximo de saque permitido, exemplo: 500 reais
        self.numero_saque = numero_saque # Contador de saques realizados
        self.limite_saques = limite_saques
        super().__init__(numero, agencia, cliente)

    def sacar(self, valor: float) -> bool:

        if self.numero_saque >= self.limite_saques:
            print(f"Você atingiu o seu limite de {self.limite_saques} saques diarios permitidos")
        elif valor > self.limite:
            print(f"Você não pode sacar mais que R$ {self.limite:.2f} Reais")
        elif valor > self._saldo:
            print("Não é possível sacar o valor informado por saldo insuficente em conta")
        else:
            self._saldo -= valor
            self.numero_saque += 1
            print(f"Saque de R$ {valor:.2f} realizado com sucesso")
