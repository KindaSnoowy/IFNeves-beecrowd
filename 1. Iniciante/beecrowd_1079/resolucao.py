# Questão 1079 - Médias Ponderadas - Nível 1
n = int(input())
k = 0

while (k < n):
  a = list(map(float, input().split()))
  x , y , z = a[0] * 2 , a[1] * 3 , a[2] * 5
  media = (x + y + z) / 10
  print(f"{media:.1f}")
  k +=1

