// Questão 3342 - Keanu - Nível 2
#include <bits/stdc++.h>


int main(){
    int n;
    scanf("%d",&n);
    int brancas,pretas;
    pretas = (n * n) / 2;
    brancas = (n * n) - pretas;
    printf("%d casas brancas e %d casas pretas\n",brancas,pretas);
    return 0;
}

