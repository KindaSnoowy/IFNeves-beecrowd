// Questão 1042 - Sort Simples - Nível 2
#include <iostream>

int main() {
  int a, b, c, menor, temp;
  std::cin >> a >> b >> c;
  int numeros[3] = {a, b, c};

  for (int i = 0; i < 3; i++) {
    menor = numeros[i];
    temp = i;
    for (int p = i + 1; p < 3; p++) {
      if (menor > numeros[p]) {
        menor = numeros[p];
        temp = p;
      }
    }
    numeros[temp] = numeros[i];
    numeros[i] = menor;
  } // Por isso que você sempre usa o algoritimo da biblioteca padrão

  for (int i = 0; i < 3; i++) {
    std::cout << numeros[i] << std::endl;
  }

  std::cout << "\n" << a << "\n" << b << "\n" << c << std::endl;
  return 0;
}

