# Questão 1049 - Animal - Nível 3
a = input()
b = input()
c = input()


def classificar(coluna,classe,alimentacao):
  if coluna[0] == "v":
    if classe[0] == "a":
      if alimentacao[0] == "c":
        print("aguia")
      else: #alimentacao[0] = "o"
        print("pomba")
    else: # mamifero
      if alimentacao[0] == "o": #onivaro
        print("homem")
      else: #herviparo
        print("vaca")
  else: #invertebrado
    if classe[0] == "i":
      if alimentacao[2] == "m":
        print("pulga")
      else:
        print("lagarta")
    else:
      if alimentacao[0] == "h":
        print("sanguessuga")
      else:
        print("minhoca")
classificar(a,b,c)
  
