using System;
namespace roshan
{
 class Calculator
 {
 public int Add(int a, int b)
 {
 return a + b;
 }
 public int Add(int a, int b, int c)
 {
 return a + b + c;
 }
 }
 class Program
 {
 static void Main(string[] args)
 {
 Calculator calc = new Calculator(); 
 Console.WriteLine("Sum of 2 numbers: " + calc.Add(10, 20)); 
 Console.WriteLine("Sum of 3 numbers: " +calc.Add(1 , 20, 30));
 Console.ReadKey();
 }
 }
}
