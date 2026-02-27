// Questão 2523 - A Mensagem de Will - Nível 2
#include <iostream>

int main() {
  std::string alfabeto;
  int letras;
  int index_letra;
  while (std::cin >> alfabeto) {
    std::cin >> letras;
    std::string resposta = "";
    for (int i = 0; i < letras; i++) {
      std::cin >> index_letra;
      resposta += alfabeto[index_letra - 1];
    }
    std::cout << resposta << "\n";
  }
  return 0;
}

