// Questão 2313 - Qual Triângulo - Nível 3
#include <cmath>
#include <iostream>

int get_lados_iguais(int a, int b, int c) {
  int x = 0;

  if (a == b) {
    x++;
  }
  if (a == c) {
    x++;
  }
  if (b == c) {
    x++;
  }
  return x;
}

bool if_triangulo_retangulo(int array[]) {
  for (int i = 0; i < 2; i++) {
    for (int j = i + 1; j < 3; j++) {
      if (array[i] < array[j]) {
        array[i] = array[i] ^ array[j];
        array[j] = array[i] ^ array[j];
        array[i] = array[i] ^ array[j];
      }
    }
  }

  if (pow(array[0], 2) == pow(array[1], 2) +
  pow(array[2], 2)) {
    return true;
  }
  return false;
}

int main() {
  int a, b, c;
  std::cin >> a >> b >> c;
  int lados[3] = {a, b, c};

  if (a < b + c && b < a + c && c < a + b) {
    std::string resposta = "Valido-";
    std::string retangulo = "Retangulo: ";

    int lados_iguais = get_lados_iguais(a, b, c);

    if (lados_iguais == 3) {
      resposta += "Equilatero";
    } else if (lados_iguais == 1) {
      resposta += "Isoceles";
    } else if (lados_iguais == 0) {
      resposta += "Escaleno";
    }
    if (if_triangulo_retangulo(lados)) {
      retangulo += "S";
    } else {
      retangulo += "N";
    }

    std::cout << resposta << "\n" << retangulo << "\n";
  } else {
    printf("Invalido\n");
  }
  return 0;
}

