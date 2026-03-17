// Questão 1003 - Soma Simples - Nível 1
using System;
using System.Globalization;
using System.Linq;

class Program
{
  public static void Main(string [] args)
  {
  
    var a = Convert.ToInt64(Console.ReadLine());
    var b = Convert.ToInt64(Console.ReadLine());
    var soma = a + b;
    Console.WriteLine($"SOMA = {soma}");
  } 
}
