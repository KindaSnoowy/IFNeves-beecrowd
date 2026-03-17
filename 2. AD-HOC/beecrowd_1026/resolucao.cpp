// Questão 1026 - Carrega ou não Carrega? - Nível 5
#include <iostream>

int main() {
  long int x, y;
  while (std::cin >> x >> y) {
    long int soma_falha = x ^ y;
    std::cout << soma_falha << std::endl;
  }
  return 0;
}

