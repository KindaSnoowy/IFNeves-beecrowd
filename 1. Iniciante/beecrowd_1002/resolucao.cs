// Questão 1002 - Área do Círculo - Nível 4
using System;
using System.Globalization;
using System.Linq;

class Program
{
  public static void Main(string [] args)
  {
    double raio , area;
    raio = double.Parse(Console.ReadLine(), CultureInfo.CreateSpecificCulture("en-US"));
    double raioQuadrado = Math.Pow(raio ,2);
    area = raioQuadrado*3.14159;
    Console.WriteLine($"A={area.ToString("F4",CultureInfo.CreateSpecificCulture("en-US"))}");
    
  } 
}
