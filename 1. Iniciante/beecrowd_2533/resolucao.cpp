// Questão 2533 - Estágio - Nível 3
#include <iostream>

int main() {
  int disciplinas;
  while (std::cin >> disciplinas) {
    int somatorio_1 = 0;
    int somatorio_2 = 0;

    for (int i = 0; i < disciplinas; i++) {
      int notas, carga_horaria;
      std::cin >> notas >> carga_horaria;
      somatorio_1 += notas * carga_horaria;
      somatorio_2 += carga_horaria;
    }
    float resposta = (float)somatorio_1 / (somatorio_2 * 100);
    printf("%.4f\n", resposta);
  }
  return 0;
}

