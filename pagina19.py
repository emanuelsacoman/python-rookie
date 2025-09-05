def menu():
    while True:
        print("\n--- MENU ---")
        print("1 - Soma da sequência")
        print("2 - Média de 10 notas")
        print("3 - Tabuada de 1 a 10")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            soma_progressao()
        elif opcao == "2":
            media_notas()
        elif opcao == "3":
            tabuada()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")

menu()

def tabuada():
    n = int(input("Digite um número entre 1 e 10: "))
    
    if 1 <= n <= 10:
        print(f"Tabuada do {n}:")
        for i in range(1, 11):
            print(f"{n} x {i} = {n * i}")
    else:
        print("Número fora do intervalo!")


def media_notas():
    notas = []
    for i in range(10):
        nota = float(input(f"Digite a nota {i+1}: "))
        notas.append(nota)

    media = sum(notas) / len(notas)
    print(f"Média da turma: {media:.2f}")

def soma_progressao():
    soma = 0
    for i in range(3, 334, 3):
        soma += i
    print(f"Soma da sequência: {soma}")