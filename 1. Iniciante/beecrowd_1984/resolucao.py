# Questão 1984 - O Enigma do Pronalândia - Nível 2
def inverter(texto : str) -> str:
    texto_novo = ''
    for _ in range(len(texto)-1,-1,-1):
        texto_novo += texto[_]
    return texto_novo 

numero = input()
print(inverter(numero).strip())
