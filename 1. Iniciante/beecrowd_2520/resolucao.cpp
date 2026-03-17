// Questão 2520 - O Último Analógimôn - Nível 5
#include <cmath>
#include <iostream>
int main() {
  int linhas, colunas;
  int posicao_pokemon[2], posicao_jogador[2];
  int n;
  while (std::cin >> linhas >> colunas) {
    int matriz[linhas][colunas];
    for (int i = 0; i < linhas; i++) {
      for (int j = 0; j < colunas; j++) {
        std::cin >> n;

        if (n == 1) {
          posicao_jogador[0] = i;
          posicao_jogador[1] = j;
        } else if (n == 2) {
          posicao_pokemon[0] = i;
          posicao_pokemon[1] = j;
        }
      }
    }
  int segundos = abs(posicao_jogador[0] - posicao_pokemon[0])
        + abs(posicao_jogador[1] - posicao_pokemon[1]);
    printf("%d\n", segundos);
  }
  return 0;
}

