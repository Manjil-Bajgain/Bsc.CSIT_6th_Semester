using System;
namespace manjil
{
 abstract class Animal
 {
 public abstract void Sound();
 }
 class Dog : Animal
 {
 public override void Sound()
 {
 Console.WriteLine("Dog Barks");
 }
 }
 class Program
 {
 static void Main(string[] args)
 {
 Animal obj = new Dog();
 obj.Sound();
 Console.ReadKey();
 }
 }
}
