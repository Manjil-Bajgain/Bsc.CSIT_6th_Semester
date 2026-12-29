using System;
namespace manjil
{
 class Test
 {
 public static void Message1()
 {
 Console.WriteLine("Message 1");
 }
 public static void Message2()
 {
 Console.WriteLine("Message 2");
 }
 }
 delegate void MyDelegate();
 class Program
 {
 static void Main(string[] args)
 {
 MyDelegate del = Test.Message1;
 del += Test.Message2;
 del();
 Console.ReadKey();
 }
 }
}
