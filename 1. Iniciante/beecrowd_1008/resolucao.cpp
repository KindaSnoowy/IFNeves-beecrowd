// Questão 1008 - Salário - Nível 2
#include <iostream>

using namespace std;
int main(){
    int number,horas;
    float salario_por_hora;
    
    cin >> number >> horas >> salario_por_hora;
    printf("NUMBER = %d\n",number);
    printf("SALARY = U$ %.2f\n", salario_por_hora * horas);
    return 0;
}
