// Questão 1002 - Área do Círculo - Nível 4
#include <iostream>
 
int main() {
    double raio;
    const double pi = 3.14159;
    std::cin >> raio;
    double area = pi * raio * raio;
    printf("A=%.4f\n",area);
    return 0;
}
