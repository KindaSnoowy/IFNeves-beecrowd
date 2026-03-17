# Questão 2235 - Andando no Tempo - Nível 1
anos = [int(k) for k in input().split()]
anos.sort(reverse = True)
soma_dos_menores = anos[1] + anos[2]
if anos[0] == anos[1] or anos[0] == anos[2] or anos[1] == anos[2]:
    print("S")
else:
    print("S" if anos[0] == soma_dos_menores else "N")
