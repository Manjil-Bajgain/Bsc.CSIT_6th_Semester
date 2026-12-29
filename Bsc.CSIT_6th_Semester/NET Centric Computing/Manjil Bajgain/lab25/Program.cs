using System;
namespace manjil
{
 class Employee<T>
 {
 public T Id;
 public string Name;
 public void Display()
 {
 Console.WriteLine("Employee Id: " + Id);
 Console.WriteLine("Employee Name: " + Name);
 }
 }
 class Program
 {
 static void Main(string[] args)
 {
 Employee<int> emp = new Employee<int>();
 emp.Id = 108;
 emp.Name = "manjil";
 emp.Display();
 Console.ReadKey();
 }
 }
}
