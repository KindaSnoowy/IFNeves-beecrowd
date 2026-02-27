// Questão 2547 - Montanha - Nível 2
#include <iostream>
#include <stdlib.h>


int main() {
    int visitantes,altura_max,altura_min;

    while (std::cin >> visitantes >> altura_min >> altura_max){
        int permitidos = 0;
        for (int i = 0; i < visitantes; i++) {
            int* altura = (int*) calloc(1,sizeof(int));
            scanf("%d",altura);
            if (*altura >= altura_min && *altura <= altura_max) {
                permitidos++;
            }
            free(altura);
        }
        printf("%d\n",permitidos);
    }
    return 0;
}

