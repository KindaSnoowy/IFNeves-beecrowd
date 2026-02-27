// Questão 1004 - Produto Simples - Nível 1
using System; 
class URI
{
  public static void Main(string []args)
  {
    int a = (int) Convert.ToInt64(Console.ReadLine());
    int b = (int) Convert.ToInt64(Console.ReadLine());
    int c = a * b;
    Console.WriteLine($"PROD = {c}");
  }
}


