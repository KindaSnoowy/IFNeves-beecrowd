# Questão 1759 - Ho Ho Ho - Nível 1
def repitir_ho(quantidade : int) -> str:
    texto = "Ho " * quantidade
    print(f'{texto[:-1]}' + '!')
numero = int(input())
repitir_ho(numero)
