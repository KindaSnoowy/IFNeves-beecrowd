// Questão 2466 - Sinuca - Nível 1
#include <stdio.h>

int get_lastball_color(int* fileira,int len){
        if (len == 1) {
          return fileira[0];
        }
        
        int new_array[len - 1];
        
        for (int i = 0; i < len - 1;i++){
          if (fileira[i] == fileira[i+1]){
            new_array[i] = 1;
          } else {
            new_array[i] = -1;
          }
        }
        
        return get_lastball_color(new_array,len - 1);
}

int main(){
        int bolas;
        scanf("%d",&bolas);
        int fileira[bolas];

        for (int i = 0; i < bolas; i++){
                scanf("%d",&fileira[i]);
        }

        int cor_ultima_bola = get_lastball_color(fileira,bolas);
        
        if (cor_ultima_bola == 1){
          printf("preta\n");
        } else {
          printf("branca\n");
        }
        return 0;
}
