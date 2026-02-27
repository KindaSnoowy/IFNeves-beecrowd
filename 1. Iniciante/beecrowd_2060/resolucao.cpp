// Questão 2060 - Desafio de Bino - Nível 1
#include <iostream>

int main() {
  int tamanho_lista;
  int numeros_lista[] = {2, 3, 4, 5};
  std::cin >> tamanho_lista;

  int lista_numeros[tamanho_lista];
  for (int i = 0; i < tamanho_lista; i++) {
    std::cin >> lista_numeros[i];
  }

  for (int i = 0; i < 4; i++) {
    int divisao_exata = 0;
    for (int j = 0; j < tamanho_lista; j++) {
      if (lista_numeros[j] % numeros_lista[i] == 0) {
        divisao_exata++;
      }
    }
    printf("%d Multiplo(s) de %d\n", divisao_exata, numeros_lista[i]);
  }

  return 0;
}

