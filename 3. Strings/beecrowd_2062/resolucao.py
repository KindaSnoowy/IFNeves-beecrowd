# Questão 2062 - OBI URI - Nível 4
def isso_esta_nela(palavra_origem, palavra_verificada):
    if palavra_origem[0:2] in palavra_verificada:
        return True
    else:
        return False


def corrigir_palavra(palavra):
    if isso_esta_nela("OBI", palavra) and len(palavra) == 3:
        resposta = "OBI"
    elif isso_esta_nela("URI", palavra) and len(palavra) == 3:
        resposta = "URI"
    else:
        resposta = palavra
    return resposta


resposta = ""
quantidade_palavras = int(input())
palavras = [k for k in input().split()]
for palavra in palavras:
    resposta += f"{corrigir_palavra(palavra)} "
print(resposta[:-1])
