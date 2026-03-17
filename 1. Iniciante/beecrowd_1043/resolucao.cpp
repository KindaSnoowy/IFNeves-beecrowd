// Questão 1043 - Triângulo - Nível 2
#include <iostream>

bool is_a_triangle(float a, float b, float c) {
  if (a < b + c && b < a + c && c < a + b) {
    return true;
  }
  return false;
}
int main() {
  float a, b, c;
  std::cin >> a >> b >> c;
  if (is_a_triangle(a, b, c)) {
    printf("Perimetro = %.1f\n", a + b + c);
  } else {
    printf("Area = %.1f\n", (((a + b) * c) / 2));
  }
  return 0;
}

