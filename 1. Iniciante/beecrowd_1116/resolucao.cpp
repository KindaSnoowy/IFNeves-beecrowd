// Questão 1116 - Dividindo X por Y - Nível 1
#include <iostream>

int main(){
    int casos,x,y;
    std::cin >> casos;
    for (int i = 0; i < casos; i++){
      std::cin >> x >> y;
      
      if (y == 0){
        printf("divisao impossivel\n");
      } else {
        float resposta =  (float) x / y;
        printf("%.1f\n",resposta);
      }
    }
    return 0;
}
