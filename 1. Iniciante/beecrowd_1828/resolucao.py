# Questão 1828 - Bazinga! - Nível 4
def vencedor_jogo(escolha1,escolha2):
    escolhas = ['papel', #0
                'pedra', #1
                'tesoura', #2
                'lagarto', #3
                'Spock'] #4
    
    for i in range(0,5):
        if escolhas[i] == escolha1:
            escolha1 = i
        if escolhas[i] == escolha2:
            escolha2 = i
            
    if escolha1 != escolha2:
        match escolha1:
            case 0:
                if escolha2 == 2 or escolha2 == 3:
                    return False
                else:
                    return True
            case 1:
                if escolha2 == 0 or escolha2 == 4:
                    return False
                else:
                    return True
            case 2:
                if escolha2 == 1 or escolha2 == 4:
                    return False
                else:
                    return True
            case 3:
                if escolha2 == 1 or escolha2 == 2:
                    return False
                else:
                    return True
            case 4:
                if escolha2 == 3 or escolha2 == 0:
                    return False
                else:
                    return True
    else:
        return None
    

def dizer_frase(condicao):
    if condicao == True:
        resposta = 'Bazinga!'
    elif condicao == False:
        resposta = 'Raj trapaceou!'
    elif condicao == None:
        resposta = 'De novo!'
    return resposta


teste_casos = int(input())
for _ in range(1,teste_casos + 1):
    sheldon_escolha , raj_escolha = input().split()
    sheldon_venceu = vencedor_jogo(sheldon_escolha,raj_escolha)
    print(f'Caso #{_}: {dizer_frase(sheldon_venceu)}')
