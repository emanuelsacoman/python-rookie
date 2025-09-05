from enum import Enum

class SituacaoAluno(Enum):
    APROVADO = "Aprovado"
    EXAME = "Exame"
    REPROVADO = "Reprovado"

def calcular_media(n1: float, n2: float):
    return (n1 + n2) / 2

def verificar_situacao(media: float):
    if media >= 6:
        return SituacaoAluno.APROVADO
    elif media >= 4:
        return SituacaoAluno.EXAME
    else:
        return SituacaoAluno.REPROVADO

def main():
    n1 = float(input("Digite a primeira nota: "))
    n2 = float(input("Digite a segunda nota: "))

    media = calcular_media(n1, n2)
    situacao = verificar_situacao(media)

    print(f"Média: {media:.2f}")
    print(f"Situação: {situacao.value}")
    
    t1 = (input("0 para sair ou qualquer tecla para continuar: "))
    
    if(t1 != "0"):
        print("\n")
        main()
    else:
        print("Fim do programa")

if __name__ == "__main__":
    main()
