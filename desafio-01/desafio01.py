menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

def depositar_valor(saldo, extrato):
    valor_depositado = float(input("Insirar o valor que deseja depositar: "))

    if valor_depositado >= 1:
        saldo += valor_depositado
        extrato += f"Depósito: R$ {valor_depositado:.2f}\n"
        print("Depósito realizado com sucesso")
    else:
        print("Só pode depositar valores acima de R$ 0 Reais")
    
    return saldo, extrato


def sacar_dinheiro(saldo, extrato, numero_saques, limite, LIMITE_SAQUES):
    valor_sacar = float(input("Digite o valor que deseja sacar: "))

    if numero_saques >= LIMITE_SAQUES:
        print(f"Você atingiu o seu limite de {LIMITE_SAQUES} saques diarios permitidos")
    elif valor_sacar > limite:
        print("Você não pode sacar mais que R$ 500 Reais")
    elif valor_sacar > saldo:
        print("Não é possível sacar o valor informado por falta de saldo insuficente em conta")
    else:
        saldo -= valor_sacar
        extrato += f"Saque: R$ {valor_sacar:.2f}\n"
        numero_saques += 1
        print(f"Saque de R$ {valor_sacar:.2f} realizado com sucesso")

    return saldo, extrato, numero_saques, 

def exibir_extrato():
    print(" Extrato ".center(45, "="))
    print(extrato)
    print(f"\nSaldo atual em conta: R$ {saldo:.2f}")
    print("".center(45, "="))

while True:
    
    opcao = input(menu)

    if opcao == "d":
        print(" Depósito ".center(45, "="))
        saldo, extrato = depositar_valor(saldo, extrato)
        print("".center(45, "="), end="\n")

    elif opcao == "s":
        print(" Saque ".center(45, "="))
        saldo, extrato, numero_saques = sacar_dinheiro(saldo, extrato, numero_saques, limite, LIMITE_SAQUES)
        print("".center(45, "="), end="\n")

    elif opcao == "e":
        exibir_extrato()

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")

    