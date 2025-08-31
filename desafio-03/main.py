from conta import Conta_Corrente
from cliente import Pessoa_Fisica

menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[u] Cadastrar usuário
[l] Mostrar usuários
[c] Criar conta
[f] Mostrar contas
[q] Sair

=> """

cliente = Pessoa_Fisica("Han Li", "02/07/1900", "12345678-11", "Ilha dos Imortais")
conta_corrente = Conta_Corrente(500, 0, 3, 1, "0001", cliente)
cliente.adicionar_conta(conta_corrente)

while True:
    opcao = input(menu)

    if opcao == "d":
        print(" Depósito ".center(45, "="))
        valor_depositado = float(input("Insirar o valor que deseja depositar: "))
        conta_corrente.depositar(valor_depositado)

        print("".center(45, "="), end="\n")

    elif opcao == "s":
        print(" Saque ".center(45, "="))  
        valor_saque = float(input("Insirar o valor que deseja sacar: "))     
        conta_corrente.sacar(valor_saque) 

        print("".center(45, "="), end="\n")

    elif opcao == "e":
        conta_corrente.saldo()

    elif opcao == "u":
        print(" Cadastrar Cliente ".center(45, "="))

    elif opcao == "l":
        print(" Todos Clintes do Banco ".center(45, "="))

    elif opcao == "c":
        print(" Criar Conta Corrente ".center(45, "="))

    elif opcao == "f":
        print(" Mostra todas as contas ".center(45, "="), end="\n")

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
