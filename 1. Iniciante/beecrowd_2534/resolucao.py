# Questão 2534 - Exame Geral - Nível 2
def consultar(opcao: int, opcoes: list[int]) -> int:
    return opcoes[opcao - 1]


def main() -> None:
    habitantes, consultas = map(int, input().split())
    notas = [int(input()) for i in range(habitantes)]
    notas.sort(reverse=True)

    for i in range(consultas):
        consulta = int(input())
        print(consultar(consulta, notas))


while True:
    try:
        main()
    except EOFError:
        break

