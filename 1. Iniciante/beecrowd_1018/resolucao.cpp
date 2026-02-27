// Questão 1018 - Cédulas - Nível 4
#include <iostream>

int main() {
  int notas[7] = {100, 50, 20, 10, 5, 2, 1};
  int nota;
  std::cin >> nota;

  std::cout << nota << std::endl;
  for (int i = 0; i < 7; i++) {
    printf("%d nota(s) de R$ %d,00\n", (nota / notas[i]), notas[i]);
    nota %= notas[i];
  }
  return 0;
}

