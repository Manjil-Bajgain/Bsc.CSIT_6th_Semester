using System;
using System.Linq;
using Microsoft.EntityFrameworkCore;

// 1. Model (Table Row)
public class Student 
{
    public int StudentId { get; set; }
    public string Name { get; set; }
}

// 2. Context (Database)
public class StudentContext : DbContext 
{
    public DbSet<Student> Students { get; set; }

    // Connects to local SQL Server Express (change connection string if needed)
    protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
    {
        optionsBuilder.UseSqlServer("Server=.;Database=StudentDb;Trusted_Connection=True;TrustServerCertificate=True;");
    }
}

// 3. Main Program
class Program 
{
    static void Main(string[] args) 
    {
        using (var db = new StudentContext())
        {
            // Auto-create database and table if they don't exist
            db.Database.EnsureCreated();

            // INSERT
            Console.WriteLine("Adding student...");
            db.Students.Add(new Student { Name = "Ram" });
            db.SaveChanges();

            // READ
            Console.WriteLine("\nAll Students in Database:");
            var list = db.Students.ToList();
            foreach (var s in list)
            {
                Console.WriteLine($"ID: {s.StudentId}, Name: {s.Name}");
            }
        }
    }
}