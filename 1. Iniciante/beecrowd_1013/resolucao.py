# Questão 1013 - O Maior - Nível 3
import math 
a , b , c = input().split() 
a , b , c = int(a),int(b),int(c)
maior = max(c,(max(a,b)))
print (f"{maior} eh o maior")
