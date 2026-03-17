// Questão 1038 - Lanche - Nível 1
#include <iostream>
#include <map>

int main() {
  int codigo, quantidade;
  std::map<int, float> tabela_precos = {
      {1, 4.0}, {2, 4.5}, {3, 5.0}, {4, 2.0}, {5, 1.5}};
  std::cin >> codigo >> quantidade;

  printf("Total: R$ %.2f\n", tabela_precos[codigo] * quantidade);
  return 0;
}

