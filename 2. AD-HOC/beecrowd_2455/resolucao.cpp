// Questão 2455 - Gangorra - Nível 1
#include <iostream>

int main(){
    int p1,c1,p2,c2;
    int resposta;
    std::cin >> p1 >> c1 >> p2 >> c2;
    int lado_esquerdo = p1 * c1; 
    int lado_direito = p2 * c2;
    
    if (lado_esquerdo > lado_direito){
        resposta = -1;
    } else if (lado_esquerdo < lado_direito){
        resposta = 1;
    } else {
        resposta = 0;
    }
    
    printf("%d\n",resposta);
    return 0;
}
