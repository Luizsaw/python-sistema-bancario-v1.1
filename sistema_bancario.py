# Sistema Bancário Simples v1.1
# Objetivo: consolidar o apredizado sobre fundamentos em python.
# Autor: Luiz Carlos Mchado
# Regras:
# O sistema deve permitir cadastro de novos usuários.
# O sisterma não deve permitir cadastrar mais de 1 usuário com o mesmo CPF.
# O sistema deve permitir abertura de contas bancárias.
# Uma conta é composta por: agência, número de conta, saldo, extrato.
# O número da conta é sequencial iniciando em "001".
# O sistema deve armazenar contas bancárias em lista.
# O sistema deve permitir o usuário ter mais de uma conta bancária, mas uma conta pertence a somente um usuário.
# O usuário pode depositar valores positivos inteiros.
# O extrato deve ser exibido com o histórico de depósitos e saques.
# O sistema deve permitir realizar 3 saques por dia, com limite de R$ 500,00 por saque.
# O saldo não pode ser negativo.

from datetime import datetime
import os

# Variáveis constantes
LIMITE_SAQUES = 3
LIMITE_DIARIO = 500

#Variáveis Globais
clientes = {}
numero_conta = 0

# Funções do sistema bancário
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def depositar():
    limpar_tela()
    if clientes: 
        valor = float(input("Informe o valor do depósito: "))
        if valor > 0:
            cpf = validar_cpf()
            conta = input("Digite o número da conta: ")
            for numero_cpf, pessoa in clientes.items():
                    if cpf == numero_cpf:
                        #Depositando valores na conta
                        for numero_conta, dados_conta in pessoa["conta"].items():
                            if conta == numero_conta:
                                dados_conta['saldo'] +=valor
                                #registrar operação no extrado
                                registro_data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                                dados_conta["extrato"].append(f"{registro_data} - Depósito: R$ {valor:.2f}")
                                valor = 0
                                print("\nValor depositado com sucesso.")
                                input("\nPressione Enter para continuar...")
                                return  
            if valor!=0:
                valor = 0
                print("Operação falhou, verifique se os dados foram inseridos.")
        else: 
            print("\nValor inválido. Operação não realizada")
        input("\nPressione Enter para continuar...")
    else: 
        print("Não existe clientes cadastrados!")
        input("\nPressione Enter para continuar...")
        
def sacar():
    limpar_tela()
    global numero_saques
    if clientes: 
        valor = float(input("Informe o valor do saque: "))
        excedeu_limite = valor > LIMITE_DIARIO
        if valor <= 0:
            print("Operação falhou! O valor informado é inválido.")
        elif excedeu_limite:
            print("Operação falhou! O valor do saque excede o limite.")
        else:
            cpf = validar_cpf()
            conta = input("Digite o número da conta: ")
            for numero_cpf, pessoa in clientes.items():
                    if cpf == numero_cpf:
                        #Sacando valores da conta
                        for numero_conta, dados_conta in pessoa["conta"].items():
                            if conta == numero_conta:
                                if dados_conta['saldo'] < valor:
                                    valor = 0
                                    print("Operação falhou! Você não tem saldo suficiente.")
                                    input("\nPressione Enter para continuar...")
                                    return
                                else:
                                    if dados_conta['quantidade_saque_diario'] >= LIMITE_SAQUES:
                                        valor = 0
                                        print("Operação falhou! Número máximo de saques excedido.")
                                        input("\nPressione Enter para continuar...")
                                        return
                                    else:
                                        dados_conta['saldo'] -=valor
                                        dados_conta['quantidade_saque_diario'] +=1
                                        #registrar operação no extrado
                                        registro_data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                                        dados_conta["extrato"].append(f"{registro_data} - Saque: R$ {valor:.2f}")
                                        valor = 0
                                        print("\nValor sacado com sucesso.")
                                        input("\nPressione Enter para continuar...")
                                        return  
            if valor!=0:
                valor = 0
                print("Operação falhou, verifique se os dados foram inseridos.")
        input("\nPressione Enter para continuar...")
    else: 
        print("Não há clientes cadastrados no banco.")
        input("\nPressione Enter para continuar...")
                
def exibir_extrato():
    extrato_emitido = False
    limpar_tela()
    if clientes: 
        cpf = validar_cpf()
        if cpf != None:
            conta = input("Digite o número da conta: ")
            for numero_cpf, pessoa in clientes.items():
                if cpf == numero_cpf:
                    for numero_conta, dados_conta in pessoa["conta"].items():
                        if conta == numero_conta:
                            print("----------------------------------------------------------------------------------------------------------------------------------------")
                            print(f"  Conta: {numero_conta}\n  Agência: {dados_conta['agencia']}\n  Saldo: {dados_conta['saldo']}\n  Extrato: \n   {dados_conta['extrato']}\n-Quantidade saque realizados hoje: {dados_conta['quantidade_saque_diario']}")
                            print("----------------------------------------------------------------------------------------------------------------------------------------")
                            input("\nPressione Enter para continuar...")
                            extrato_emitido = True
                            return
            if extrato_emitido == False:
               print("Conta não encontrada.")   
            input("\nPressione Enter para continuar...")
    else: 
        print("Não existe clientes cadastrados!")
        input("\nPressione Enter para continuar...")

def cadastrar_cliente(cpf):
    global clientes
    limpar_tela()
    if cpf in clientes:
        print("Este cliente possui conta:")
        listar_contas(cpf)
        
        op = input("\nGostaria de abrir uma nova conta? sim = s/não = n: ")
        if(op=="s"):
            print(f"\nAdicionar uma nova conta ao CPF: {cpf}")
            agencia = input("\nInforme o número da agência: ")
            for chave, pessoa in clientes.items():
                if cpf == chave:
                    #adicionando nova conta
                    dados_conta = { "agencia": agencia, "saldo": 0, "quantidade_saque_diario": 0, "extrato": []}
                    pessoa["conta"][gerar_numero_conta()] = dados_conta
                    print("Conta Adicionada com sucesso.")
                    input("\nPressione Enter para continuar...")
        return
    #Cadastro de novo cliente
    if cpf != None:
        print("Cadastro de novo cliente...")
        agencia = input("\nInforme o número da agência: ")
        pessoa = {
            "nome": input("Informe o nome completo: "),
            "data_nascimento": input("Informe a data de nascimento: "),
            "cpf": cpf,
            "endereco": {
                "logradouro": input("Informe o nome da rua: "),
                "bairro": input("Informe o nome do bairro: "),
                "cidade": input("Informe o nome da cidade: "),
                "estado": input("Informe o nome do estado: ")
            },
            "conta": {
            gerar_numero_conta(): {
                "agencia": agencia,
                "saldo": 0,
                "quantidade_saque_diario": 0,
                "extrato": []
                }
            }
        }
        #Cadastra o "cpf" como chave e "pessoa" como valor
        clientes[cpf] = pessoa
        print("Pessoa cadastrada com sucesso!")
        input("\nPressione Enter para continuar...")

def abrir_conta():
    cadastrar_cliente(validar_cpf())

def listar_clientes():
    limpar_tela()
    if clientes:  
        print("Lista de clientes cadastrados no banco: ")
        for cpf, pessoa in clientes.items():
            print("----------------------------------------------------------------------------------------------------------------------------------------")
            print(f"-Nome: {pessoa['nome']}\n-CPF: {cpf}\n-Data de nascimento: {pessoa['data_nascimento']}\n-Endereço: {pessoa['endereco']['logradouro']}, {pessoa['endereco']['bairro']}, {pessoa['endereco']['cidade']}/{pessoa['endereco']['estado']} \n-Contas vinculadas:")
            print("----------------------------------------------------------------------------------------------------------------------------------------")
            for numero_conta, dados_conta in pessoa["conta"].items():
                print(f"  Conta: {numero_conta}\n  Agência: {dados_conta['agencia']}\n  Saldo: {dados_conta['saldo']}\n  Extrato: \n   {dados_conta['extrato']}\n-Quantidade saque realizados hoje: {dados_conta['quantidade_saque_diario']}")
                print("----------------------------------------------------------------------------------------------------------------------------------------") 
        input("\nPressione Enter para continuar...")
    else: 
        print("Não há clientes cadastrados no banco.")
        input("\nPressione Enter para continuar...") 
         
def listar_contas(cpf):
    for numero_cpf, pessoa in clientes.items():
        if cpf == numero_cpf: print(f"CPF: {numero_cpf}\nNome: {pessoa['nome']}\nContas vinculadas:")
        for numero_conta, dados_conta in pessoa["conta"].items():
            if cpf == numero_cpf: print(f"  Agência: {dados_conta['agencia']} | Conta: {numero_conta}")
  
def validar_cpf():
    cpf = input("Informe os 11 números do CPF sem ponto ou traço: ")
    
    if "." in cpf or "-" in cpf:
        print("CPF inválido. Não use pontos ou traços.")
        input("\nPressione Enter para continuar...")
        return None
    
    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido. Deve conter exatamente 11 números.")
        input("\nPressione Enter para continuar...")
        return None
    
    return cpf

def gerar_numero_conta():
    global numero_conta
    numero_conta+=1
    #formata o numero da conta no formato de 3 digitos iniciando em "001".
    numero_conta_formatado = str(numero_conta).zfill(3)
    return numero_conta_formatado
    
# Loop principal
def main():
    menu = """
# Sistema Bancário Simples v1.1

 ____________________
|________Menu________|
|                    |
|[a] Abrir conta     |
|[d] Depositar       |
|[s] Sacar           |
|[e] Extrato         |
|[l] Listar clientes |
|[q] Sair            |
|____________________|

=> """

    while True:
        limpar_tela()
        opcao = input(menu)
        if opcao == "a":
            abrir_conta()
        elif opcao == "d":
            depositar()
        elif opcao == "s":
            sacar()
        elif opcao == "e":
            exibir_extrato()
        elif opcao == "l":
            listar_clientes()
        elif opcao == "q":
            break
        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")
            input("\nPressione Enter para continuar...")
            limpar_tela()

if __name__ == "__main__":
    main()

# Fim do sistema bancário simples