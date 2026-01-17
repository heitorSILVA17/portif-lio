import sys
import time
import random

print("=== SISTEMA BANCÁRIO EXPERIMENTAL ===")

saldo = 1000
usuarios = ["carlinhos maia", "cleiton", "jorjao"]
senhas = {"carlinhos maia": "1234", "cleiton": "1111", "jorjao": "1804"}

historico = []
usuario_atual = None
logado = False


def login():
    global usuario_atual
    print("\nLOGIN")
    usuario = input("Utilizador: ")
    senha = input("Senha: ")

    if usuario not in usuarios:
        print("Utilizador inexistente")
        return False

    if senha == senhas[usuario]:
        usuario_atual = usuario
        print("Login com sucesso")
        return True
    else:
        print("Senha errada")
        return False


def mostrar_menu():
    print("\n1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Transferir")
    print("5 - Histórico")
    print("6 - Sair")


def ver_saldo():
    print(f"Saldo actual: €{saldo}")


def depositar():
    global saldo
    valor = int(input("Valor a depositar: "))
    valor = abs(valor)
    saldo += valor
    historico.append(f"Depósito de €{valor}")
    print("Depósito realizado")


def sacar():
    global saldo
    valor = int(input("Valor a sacar: "))
    if valor > saldo:
        print("Saldo insuficiente")
    else:
        saldo -= valor
        historico.append(f"Levantamento de €{valor}")
        print("Levantamento realizado")


def transferir():
    global saldo
    destino = input("Destino: ")
    if destino not in usuarios:
        print("Destino inválido")
        return

    valor = int(input("Valor: "))
    if valor > saldo:
        print("Saldo insuficiente")
    else:
        saldo -= valor
        historico.append(f"Transferência de €{valor} para {destino}")
        print("Transferência realizada")


#  LOGIN
tentativas = 3
while tentativas > 0:
    logado = login()
    if logado:
        break
    tentativas -= 1
    print("Tentativas restantes:", tentativas)

if not logado:
    print("Conta bloqueada")
    sys.exit()


# MENU
while True:
    mostrar_menu()
    opcao = input("Escolha: ")

    if opcao == "1":
        ver_saldo()
    elif opcao == "2":
        depositar()
    elif opcao == "3":
        sacar()
    elif opcao == "4":
        transferir()
    elif opcao == "5":
        for item in historico:
            print(item)
    elif opcao == "6":
        print("A sair...")
        sys.exit()
    else:
        print("Opção inválida")

    time.sleep(1)
