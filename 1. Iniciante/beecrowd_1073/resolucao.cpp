// Questão 1073 - Quadrado de Pares - Nível 1
#include <iostream>

int main(){
    int numero;
    std::cin >> numero;
    
    for (int i = 2;i <= numero; i += 2){
        std::cout << i << "^2 = " << i * i << "\n";
    }
    return 0;
}
