def desenhar_linha(tamanho: int):
    print("_" * tamanho)


def imprimir_lista(lista):
    for i, valor in enumerate(lista, start=1):
        print(f"{i} - {valor}")


def media_lista(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def menu():
    while True:
        print("\n=== MENU DE FUNÇÕES ===")
        print("1 - Desenhar uma linha")
        print("2 - Imprimir lista numerada")
        print("3 - Calcular média de uma lista de números")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            tamanho = int(input("Digite o tamanho da linha: "))
            desenhar_linha(tamanho)

        elif opcao == "2":
            qtd = int(input("Quantos elementos terá a lista? "))
            lista = []
            for i in range(qtd):
                item = input(f"Digite o {i+1}º elemento: ")
                lista.append(item)
            imprimir_lista(lista)

        elif opcao == "3":
            qtd = int(input("Quantos números terá a lista? "))
            numeros = []
            for i in range(qtd):
                numero = float(input(f"Digite o {i+1}º número: "))
                numeros.append(numero)
            print(f"Média: {media_lista(numeros):.2f}")

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu()
