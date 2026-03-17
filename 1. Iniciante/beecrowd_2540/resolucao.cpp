// Questão 2540 - Impeachment do Líder - Nível 4
#include <iostream>

int main() {
  int numero_jogadores;
  while (std::cin >> numero_jogadores) {
    int escolha;
    float dois_terco = (float)numero_jogadores * (2.0 / 3.0);
    int contagem_sim = 0;

    for (int i = 0; i < numero_jogadores; i++) {
      std::cin >> escolha;
      if (escolha == 1) {
        contagem_sim++;
      }
    }
    if (contagem_sim < dois_terco) {
      printf("acusacao arquivada\n");
    } else {
      printf("impeachment\n");
    }
  }
  return 0;
}

