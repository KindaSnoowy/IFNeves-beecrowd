// Questão 1197 - Volta à Faculdade de Física - Nível 1
#include <stdio.h>

int main() {
  int v, t;
  char buffer[64];
  while (fgets(buffer, 64, stdin) != NULL) {
    sscanf(buffer, "%d %d", &v, &t);
    printf("%d\n", v * t * 2);
  }
  return 0;
}

