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

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
AGENCIA = "0001"

usuarios = []
contas_correntes = []

def depositar(saldo, valor, extrato, /):
    if valor >= 1:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso")
    else:
        print("Só pode depositar valores acima de R$ 0 Reais")
    
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    if numero_saques >= limite_saques:
        print(f"Você atingiu o seu limite de {limite_saques} saques diarios permitidos")
    elif valor > limite:
        print("Você não pode sacar mais que R$ 500 Reais")
    elif valor > saldo:
        print("Não é possível sacar o valor informado por falta de saldo insuficente em conta")
    else:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print(f"Saque de R$ {valor:.2f} realizado com sucesso")

    return saldo, extrato, numero_saques, 

def exibir_extrato(saldo, /, *, extrato):
    print(" Extrato ".center(45, "="))
    print(extrato)
    print(f"\nSaldo atual em conta: R$ {saldo:.2f}")
    print("".center(45, "="))

def exibir_clientes():
    for cliente in usuarios: 
        print(cliente)

def exibir_contas():
    for conta in contas_correntes:
        print(f"\nAgência: {conta["agencia"]}")
        print(f"Conta: {conta["numero_conta"]}")
        print(f"Titular: {conta["usuario"]["nome"]}\n")
        print("".center(45, "="))

def criar_usuario():
    cpf = input("Digite o seu CPF (somente números): ").replace(".", "").replace("-", "")
    usuario = filtrar_usuario(cpf)

    if usuario:
        print("Já existe um usuário cadastrado com esse CPF")
        return
    
    nome = input("Digite o nome completo: ")
    data = input("Digite a data de nascimento (dd/mm/ano): ")
    endereco = input("Digite o endereço (logradouro, nº - bairro - cidade/sigla estado): ")

    usuarios.append({"nome": nome, "data_nascimento": data, "cpf": cpf, "endereco": endereco})
    print(" Usuário cadastrado com sucesso ".center(45, "="))

def criar_conta_corrente():
    cpf = input("Digite o CPF do usuário: ").replace(".", "").replace("-", "")
    numero_conta = len(contas_correntes) + 1
    usuario = filtrar_usuario(cpf)

    if usuario:
        contas_correntes.append({"agencia": AGENCIA, "numero_conta": numero_conta, "usuario": usuario})
        print(" Conta criada com sucesso ".center(45, "="))
    else: 
        print("Não existe usuário com esse número de CPF")

def filtrar_usuario(cpf):
    for usuario in usuarios:
        if cpf == usuario["cpf"]:
            return usuario

while True:
    
    opcao = input(menu)

    if opcao == "d":
        print(" Depósito ".center(45, "="))
        valor_depositado = float(input("Insirar o valor que deseja depositar: "))
        saldo, extrato = depositar(saldo, valor_depositado, extrato)

        print("".center(45, "="), end="\n")

    elif opcao == "s":
        print(" Saque ".center(45, "="))
        valor_sacar = float(input("Digite o valor que deseja sacar: "))
        
        saldo, extrato, numero_saques = sacar(saldo=saldo, valor=valor_sacar, extrato=extrato, numero_saques=numero_saques, limite=limite, limite_saques=LIMITE_SAQUES)

        print("".center(45, "="), end="\n")

    elif opcao == "e":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "u":
        print(" Cadastrar Cliente ".center(45, "="))
        criar_usuario()

    elif opcao == "l":
        print(" Todos Clintes do Banco ".center(45, "="))
        exibir_clientes()

    elif opcao == "c":
        print(" Criar Conta Corrente ".center(45, "="))
        criar_conta_corrente()

    elif opcao == "f":
        print(" Mostra todas as contas ".center(45, "="), end="\n")
        exibir_contas()

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")

    