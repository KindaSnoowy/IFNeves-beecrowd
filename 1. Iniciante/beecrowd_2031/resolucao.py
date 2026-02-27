# Questão 2031 - Pedra, Papel, Ataque Aéreo - Nível 2
def escolha_caso(escolha_um, escolha_dois,escolhas):
    if escolha_um == escolha_dois == 'ataque':
        return  'Aniquilacao mutua'
    elif escolha_um == escolha_dois == 'pedra':
        return 'Sem ganhador'
    elif escolha_um == escolha_dois == 'papel':
        return 'Ambos venceram'
    elif escolha_um != 'ataque' and escolha_dois != 'ataque' and escolha_um != escolha_dois:
        return f'{escolhas["pedra"]} venceu'
    else: return f'{escolhas["ataque"]} venceu'
        
testes = int(input())
for i in range(0,testes):
    jogador_um = input()
    jogador_dois = input()
    jogadores = {f'{jogador_um}': 'Jogador 1',
                 f'{jogador_dois}': 'Jogador 2'}
    print(resposta := escolha_caso(jogador_um, jogador_dois, jogadores))

