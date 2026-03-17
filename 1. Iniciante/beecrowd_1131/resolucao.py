# Questão 1131 - Grenais - Nível 1
final_do_programa = False
fim_das_estastitiscas = False
grenal = 0
vitorias_do_inter = 0
vitorias_do_gremio = 0
empate = 0
while (final_do_programa == False):
    while (fim_das_estastitiscas == False):
         inter , gremio = map(int, input().split())
         grenal += 1
         if inter > gremio:
             vitorias_do_inter +=1
         elif gremio > inter:
             vitorias_do_gremio +=1
         else:
             empate +=1
         print("Novo grenal (1-sim 2-nao)")     
         resposta = input()
         if resposta == "1":
             pass
         elif resposta == "2":
             fim_das_estastitiscas = True
         else:
             pass 
    if vitorias_do_gremio > vitorias_do_inter:
        resposta = "Gremio venceu mais"
    elif vitorias_do_inter > vitorias_do_gremio:
        resposta = "Inter venceu mais"
    else:
        resposta = "Nao houve vencedor"
    final_do_programa = True
print(f'''{grenal} grenais
Inter:{vitorias_do_inter}
Gremio:{vitorias_do_gremio}
Empates:{empate}
{resposta}''')
            
    
