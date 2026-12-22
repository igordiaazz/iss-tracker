from localizar import localizar

while True:
    print("---ISS TRACKER---")
    print("0. Obter localização")
    print("1. Sair")

    escolha = int(input("Digite um número: "))
    if escolha == 0:
        localizar()
    elif escolha == 1:
        print("Saindo...")
        break
    else:
        print("opção inválida!")